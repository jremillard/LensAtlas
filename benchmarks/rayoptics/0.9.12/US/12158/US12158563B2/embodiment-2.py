"""Miniature camera lens, 5 elements, 1.515 mm, f/2.23. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 550.0  # nm
STOP = 2
EPD = 0.076  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (23.105, 0.46195, -0.72376, 1.0279, -1.0242, 0.65258, -0.2394, 0.032909, 0.0, 0.0),
    2: (50.643, 0.67589, -1.9827, 4.6932, -7.6633, 7.7241, -4.4163, 1.0961, 0.0, 0.0),
    3: (9.9117, 0.34821, -31.397, 1011.8, -19452.0, 229180.0, -1621900.0, 6387500.0, -11448000.0, 4020100.0),
    4: (-0.25546, -1.1158, 6.0624, 139.22, -3125.1, 30120.0, -164690.0, 525850.0, -916980.0, 676640.0),
    5: (3.867, -2.4987, 17.018, -101.8, 452.46, -1373.0, 2729.8, -3403.9, 2414.5, -742.83),
    6: (-14.333, -0.39291, 1.7177, -7.5755, 25.753, -58.343, 85.928, -80.363, 43.499, -10.331),
    7: (7.77, 0.34689, 0.11563, -2.9537, 10.181, -19.277, 23.644, -19.44, 9.8931, -2.3299),
    8: (-1.3295, 1.2072, -6.1979, 19.775, -43.572, 65.877, -66.692, 43.223, -16.095, 2.5915),
    9: (-0.49778, 0.058198, -1.6983, 3.822, -5.1923, 4.292, -2.0329, 0.47312, -0.022747, -0.0064482),
    10: (-4.7855, 0.095056, -0.80527, 1.3824, -1.4285, 0.94132, -0.38983, 0.097391, -0.013332, 0.00076327),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.328, 0.281, 1.5444),  # 1
    (-10.31, 0.405, None),
    (-1.821, 0.354, 1.5444),
    (-0.897, 0.055, None),
    (1.908, 0.19, 1.661),  # 5
    (1.122, 0.13, None),
    (-4.268, 1.047, 1.5444),
    (-0.558, 0.043, None),
    (1.444, 0.3, 1.661),
    (0.626, 0.45, None),  # 10
    (0.0, 0.21, 1.5168),
    (0.0, 0.423, None),  # 12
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
