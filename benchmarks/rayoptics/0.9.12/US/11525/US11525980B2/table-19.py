"""Wide-angle lens, 5 elements, 2.15 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-11.4502, 0.0010937, -1.9605e-05, 2.4717e-07, -2.001e-09, 9.1486e-12, -1.6507e-14, 0.0),
    2: (87.8544, 0.008224, -0.001099, 0.00011878, -7.1968e-06, 2.3973e-07, -3.2605e-09, 0.0),
    3: (-13.7954, 0.006597, -0.00020558, 2.5133e-06, -2.7821e-07, 8.2506e-09, -6.4665e-11, 0.0),
    4: (47.0075, 0.016652, 0.0017172, -0.00082107, 0.00030038, -5.8674e-05, 6.6169e-06, -3.1001e-07),
    6: (7.1912, -0.0034507, -0.00081395, 0.00043947, -0.00027718, 8.3335e-05, -1.3157e-05, 8.0987e-07),
    7: (0.6228, -0.00043996, 4.3268e-05, -4.059e-05, 7.9452e-06, -8.4803e-07, 2.3037e-08, 9.5226e-10),
    10: (-36.6214, -0.0033115, 0.00014211, -0.00022087, 5.918e-05, -9.2725e-06, 7.5441e-07, -2.6198e-08),
    11: (-51.9719, -0.0014974, -0.00053869, 7.6416e-05, -1.3185e-05, 1.3096e-06, -6.4807e-08, 1.273e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.7253, 1.2, 1.53),  # 1
    (0.0, 2.4637, None),
    (-8.0825, 1.2028, 1.53),
    (18.6855, 2.3718, None),
    (0.0, 0.3681, None),  # 5
    (-10.1466, 1.8783, 1.62),
    (-4.01, 0.848, None),
    (8.4132, 2.5813, 1.64),
    (-7.8237, 1.6924, None),
    (14.4136, 2.9334, 1.62),  # 10
    (74.8651, 0.2732, None),
    (0.0, 0.55, 1.52),
    (0.0, 0.0507, None),
    (0.0, 0.5, 1.52),
    (0.0, 0.451474, None),  # 15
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
