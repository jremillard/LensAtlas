"""Camera lens, 5 elements, 16.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.87  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-2.0785, 0.0042972, -0.00013833, 4.0303e-05, -2.0939e-05, 7.6629e-06, -1.8859e-06, 2.2778e-07, -1.0568e-08, -7.0272e-11),
    2: (98.858, -0.010839, 0.020895, -0.018049, 0.01072, -0.0044153, 0.0011981, -0.00020141, 1.8922e-05, -7.5864e-07),
    3: (8.2758, -0.023427, 0.025229, -0.019189, 0.010921, -0.0044784, 0.0012384, -0.00021449, 2.0852e-05, -8.6682e-07),
    4: (-0.4055, -0.015687, 0.0092062, -0.0050414, 0.0025241, -0.0011182, 0.00038899, -8.8753e-05, 1.1285e-05, -6.0045e-07),
    5: (56.0406, 0.013714, -0.0068054, 0.011638, -0.012927, 0.0083056, -0.0032635, 0.00077604, -0.00010281, 5.8297e-06),
    6: (-25.0262, -0.010501, 0.0099159, 0.030513, -0.058173, 0.046813, -0.021298, 0.0056797, -0.00082841, 5.1034e-05),
    7: (98.9999, -0.052897, 0.021096, 0.04379, -0.083942, 0.068849, -0.032148, 0.0088216, -0.0013247, 8.3957e-05),
    8: (-0.5634, -0.036144, 0.0090999, 0.016883, -0.026517, 0.020907, -0.0098846, 0.0028092, -0.00044028, 2.9129e-05),
    9: (-18.2986, -0.025196, 0.0023955, -0.00012089, 0.0010249, -0.00096839, 0.00044017, -0.00011051, 1.4859e-05, -8.4167e-07),
    10: (-32.3859, -0.016397, 0.00059696, 0.0010888, -0.00057333, 0.00015747, -2.2793e-05, 8.4294e-07, 2.1156e-07, -2.2498e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.8844, 1.88, 1.54),  # 1
    (-24.509, 0.05, None),
    (313.9916, 0.52, 1.65),
    (5.0345, 1.2259, None),
    (-57.2329, 0.73, 1.65),  # 5
    (-7.7102, 0.05, None),
    (20.0943, 0.64, 1.54),
    (5.8393, 1.5441, None),
    (16.9378, 0.71, 1.54),
    (9.0427, 5.7708, None),  # 10
    (0.0, 0.21, 1.52),
    (0.0, 1.8709, None),  # 12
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
