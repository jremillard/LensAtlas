"""Camera lens, 7 elements, 18.34 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.92  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (3.4263, 0.000182031, 2.87806e-08, 1.09332e-07, -1.1934e-09),
    13: (-2.05587, 0.000176087, 3.91574e-06, 1.04887e-07, -4.66251e-10),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-51.599, 0.8, 1.48749),  # 1
    (16.2, 1.62, None),
    (-20.195, 0.8, 1.74077),
    (-77.866, 0.2, None),
    (17.381, 2.39, 1.83481),  # 5
    (-14.223, 0.8, 1.76182),
    (-26.356, 1.51, None),
    (0.0, 1.0, None),
    (13.693, 3.11, 1.83481),
    (-8.619, 0.8, 1.6727),  # 10
    (12.644, 2.02, None),
    (-12.12, 1.2, 1.8061),
    (-13.772, 12.28, None),
    (0.0, 1.4, 1.5168),
    (0.0, 0.497159, None),  # 15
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
