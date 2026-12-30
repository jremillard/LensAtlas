"""Miniature camera lens, 6 elements, 5.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.29  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.0096, -0.012, -0.0028, -0.0056, 0.0108, -0.0055, 0.0006, 0.0),
    2: (6.8208, -0.0703, 0.1647, -0.1039, 0.0558, -0.0262, 0.0049, 0.0),
    3: (1.6967, -0.0587, 0.171, -0.0867, 0.0212, -0.0038, 0.0, 0.0),
    4: (-1.0, -0.023, 0.0367, -0.0304, 0.011, -0.0021, 0.0, 0.0),
    5: (-1.0, 0.037, 0.1078, -0.1449, 0.0991, -0.0183, 0.0, 0.0),
    6: (4.533, 0.033, 0.0988, 0.0315, -0.2377, 0.3026, 0.0, 0.0),
    8: (0.0, -0.1704, 0.023, -0.0312, 0.1046, -0.1353, 0.0, 0.0),
    9: (0.0, -0.088, 0.0581, -0.0092, 0.0517, -0.0419, 0.0, 0.0),
    10: (0.0, -0.187, 0.0217, 0.1272, -0.1279, 0.0583, -0.0133, 0.0012),
    11: (0.0, -0.2425, 0.1625, -0.0975, 0.0387, -0.0101, 0.0016, -0.0001),
    12: (0.0, -0.0679, 0.0965, -0.0924, 0.0438, -0.0108, 0.0014, -0.0001),
    13: (-1.0, -0.0814, 0.0427, -0.0157, 0.0009, 0.0009, -0.0002, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.6895, 0.544, 1.544),  # 1
    (4.4223, 0.03, None),
    (3.2222, 0.7712, 1.544),
    (265.4716, 0.276, None),
    (-7.334, 0.23, 1.661),  # 5
    (3.4564, 0.2335, None),
    (0.0, 0.14, None),
    (-8.2603, 0.2301, 1.671),
    (-6.4413, 0.8882, None),
    (14.7984, 0.25, 1.544),  # 10
    (2.0302, 0.154, None),
    (11.7001, 0.862, 1.65),
    (-11.0395, 0.1, None),
    (0.0, 0.21, 1.519),
    (0.0, 0.5061, None),  # 15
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
