"""Miniature camera lens, 6 elements, 2.469 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.12  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-32.87, 0.024426, -0.0044444, 0.00060935, -5.4657e-05, 2.9979e-06, -9.0265e-08, 1.1113e-09, 0.0, 0.0),
    2: (13.832, 0.12472, -0.14087, 0.25773, -0.32422, 0.27578, -0.15502, 0.055344, -0.011264, 0.00097652),
    3: (-73.66, -0.091043, 0.31544, -4.5077, 33.934, -156.07, 442.61, -751.3, 696.07, -269.6),
    4: (73.132, -0.30857, 0.28971, -0.21978, -0.25448, 1.1832, -1.7797, 1.4001, -0.57222, 0.095221),
    5: (-6.7953, -0.18113, 0.24792, -0.33512, 0.35941, -0.25572, 0.11716, -0.033402, 0.0054137, -0.00038144),
    6: (-15.437, 0.047015, -0.24892, 0.28664, -0.22594, 0.12326, -0.043497, 0.0092552, -0.0010683, 5.5932e-05),
    7: (-10.377, 0.054472, -0.34826, 0.36474, -0.19378, 0.038394, 0.016893, -0.013576, 0.0035908, -0.00034949),
    8: (-24.914, 0.091563, -0.30361, 0.30308, -0.17402, 0.065857, -0.016683, 0.0026991, -0.00024806, 9.7096e-06),
    9: (-17.657, 0.068112, -0.073691, 0.026336, -0.00186, -0.0012999, 0.00042746, -5.8789e-05, 3.9515e-06, -1.0588e-07),
    10: (1.0308, -0.14659, 0.16161, -0.11339, 0.047963, -0.012592, 0.0020765, -0.00021003, 1.1906e-05, -2.8873e-07),
    11: (-4.5, -0.14176, 0.0076128, 0.025012, -0.016655, 0.0057786, -0.001171, 0.0001355, -8.1903e-06, 1.9867e-07),
    12: (-0.91356, -0.13671, 0.039872, -0.0087803, 0.0013844, -0.000148, 1.0118e-05, -4.1626e-07, 9.2953e-09, -8.6128e-11),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-3.814, 0.848, 1.5388),  # 1
    (6.447, 1.313, None),
    (-28.575, 0.942, 1.5444),
    (-10.966, 0.109, None),
    (2.448, 1.189, 1.5267),  # 5
    (-2.917, 0.113, None),
    (10.836, 0.285, 1.67),
    (2.738, 0.158, None),
    (2.373, 0.929, 1.5346),
    (5.314, 0.794, None),  # 10
    (2.269, 0.745, 1.64),
    (1.767, 0.28, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.691, None),  # 14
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
