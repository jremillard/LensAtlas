"""Camera lens, 4 elements, 3.59 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.18  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.7802, -0.14974, -0.01159, -0.013037, 8.8731e-05),
    4: (-0.06596, -0.032637, 0.024875, -0.0087377, 0.0024213),
    5: (-4.1139, 0.040233, -0.014737, 0.0034665, -0.00039192),
    6: (-0.82795, -0.023273, 0.00013381, 0.0009871, -0.00023275),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.3062, 1.3, 1.68893),  # 1
    (0.0, 0.85, None),
    (-1.254, 1.1, 1.4902),
    (-1.45, 0.1, None),
    (1.5033, 1.05, 1.4902),  # 5
    (1.8025, 1.56, None),
    (0.0, 0.5, 1.5168),
    (0.0, -0.004610766, None),  # 8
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
