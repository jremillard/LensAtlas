"""Miniature camera lens, 6 elements, 3.388 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.17  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (0.2129, -0.0281, 0.1894, -0.8996, 2.7908, -5.3196, 5.3533, -2.1578, -0.1937, 0.0343),
    2: (29.2881, -0.0926, 0.0575, 0.2737, -2.0198, 5.0333, -9.4528, 7.645, -1.2765, 0.2712),
    3: (68.7498, -0.1803, 0.3564, -0.3839, -0.7164, 2.0814, -4.2337, 1.0801, 2.4804, 0.4399),
    4: (12.0931, -0.178, 0.0676, 1.8171, -8.4692, 16.4629, -16.6478, 6.1387, 0.9947, -0.5149),
    5: (-90.2631, -0.0787, -0.0702, -0.6834, 5.3472, -22.8262, 52.3354, -62.2405, 30.1466, -0.6454),
    6: (83.5022, -0.0792, 0.1894, -1.7734, 5.4149, -10.2017, 11.915, -8.7172, 3.6403, -0.3455),
    7: (0.7175, -0.0377, 0.0899, 0.013, -0.0326, -0.0659, -0.001, 0.0839, 0.1008, -0.1239),
    8: (7.3481, -0.0892, 0.1045, -0.2277, 0.4978, -0.3371, 0.0275, 0.0369, -0.0079, 0.0016),
    9: (-51.7614, 0.0192, 0.0815, 0.005, -0.6838, 1.2117, -1.0743, 0.5271, -0.1369, 0.0154),
    10: (-10.524, -0.1476, 0.8015, -1.2816, 1.1344, -0.6744, 0.2569, -0.0539, 0.0046, 2.05e-05),
    11: (-0.7987, -0.0965, 0.033, -0.0013, 0.0009, -0.0008, 0.0002, -1.4e-05, -6.7e-08, 4.16e-08),
    12: (-8.429, -0.1018, 0.0432, -0.0198, 0.0082, -0.0021, 0.0003, -1.6e-05, -5.3e-08, 2.7e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.4530945, 0.497089, 1.5445),  # 1
    (5.5331834, 0.086, None),
    (7.05508748, 0.193257, 1.6613),
    (3.1336421, 0.165401, None),
    (5.9242211, 0.360717, 1.5445),  # 5
    (-10.079224, 0.151247, None),
    (-1.9139194, 0.246014, 1.6397),
    (-3.5736153, 0.212066, None),
    (7.28402932, 0.558549, 1.5445),
    (-1.3188902, 0.126124, None),  # 10
    (-5.1488168, 0.59952, 1.5348),
    (1.3527925, 0.399996, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.530699, None),  # 14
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
