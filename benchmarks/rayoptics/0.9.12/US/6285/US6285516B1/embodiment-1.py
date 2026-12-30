"""Camera lens, 6 elements, 7.95 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.0028795, -0.003481394, 0.0001482759, -6.354846e-05, 3.554606e-06),
    2: (-0.5068076, -5.366969e-06, 0.0004633233, -0.0001581623, 1.310622e-05),
    6: (-1.0995583, 0.002504798, 0.0009335844, -0.000141418, 2.781313e-06),
    7: (-0.5982787, 0.003480994, 0.0003135343, 3.232037e-05, -7.154822e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.4864, 0.5, 1.64769),  # 1
    (4.0938, 0.3517, None),
    (6.1789, 1.87989, 1.83481),
    (-4.9052, 0.6, None),
    (0.0, 2.42869, None),  # 5
    (-5.5, 1.31871, 1.8061),
    (-3.7203, 0.50022, None),
    (-4.4947, 0.5, 1.84666),
    (14.491, 0.22442, None),
    (28.5709, 3.01767, 1.83481),  # 10
    (-5.3613, 4.80471, None),
    (0.0, 1.78, 1.5168),
    (0.0, -0.04286099, None),  # 13
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
