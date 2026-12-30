"""Wide-angle lens, 6 elements, 2.677 mm, f/2.2411. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.13  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (11.815, 0.242, -0.203, 0.181, -0.136, 0.076, -0.031, 0.008, -0.001, 0.0),
    2: (10.543, 0.222, 1.125, -7.742, 29.032, -67.347, 99.211, -90.082, 45.93, -10.122),
    3: (-7.801, -0.134, 2.268, -21.016, 121.494, -457.3, 1112.6, -1685.1, 1442.0, -532.1),
    4: (-1.392, -0.18, 1.181, -5.663, 16.973, -34.192, 45.484, -38.272, 18.441, -3.886),
    5: (0.011, -0.275, 0.996, -3.235, 7.171, -10.986, 11.373, -7.634, 3.011, -0.531),
    6: (-0.918, -0.21, 0.307, -0.394, 0.306, -0.092, -0.048, 0.046, -0.009, -0.001),
    7: (74.489, 0.014, 0.02, -0.117, 0.252, -0.345, 0.294, -0.149, 0.041, -0.005),
    8: (-0.917, 0.178, -0.508, 0.913, -1.101, 0.868, -0.442, 0.139, -0.024, 0.002),
    9: (42.436, 0.164, -0.527, 0.811, -0.851, 0.594, -0.271, 0.076, -0.012, 0.001),
    10: (-4.159, 0.065, -0.186, 0.179, -0.098, 0.033, -0.007, 0.001, 0.0, 0.0),
    11: (-4.973, -0.198, -0.025, 0.095, -0.051, 0.015, -0.003, 0.0, 0.0, 0.0),
    12: (-0.808, -0.33, 0.172, -0.071, 0.022, -0.005, 0.001, 0.0, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.3584, 0.3632, 1.5459),  # 1
    (3.4195, 0.6575, None),
    (4.1502, 1.0377, 1.5459),
    (-1.5052, 0.03, None),
    (4.2325, 0.35, 1.6795),  # 5
    (2.1214, 0.4413, None),
    (-12.2048, 0.9204, 1.5459),
    (-1.6005, 0.0423, None),
    (14.5143, 0.39, 1.6461),
    (11.2378, 0.4819, None),  # 10
    (4.1654, 0.46, 1.6461),
    (1.3068, 0.2308, None),
    (0.0, 0.11, 1.5183),
    (0.0, 0.626, None),  # 14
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
