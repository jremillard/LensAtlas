"""Wide-angle lens, 5 elements, 2.99 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.15  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (0.5304, -0.040744, 0.66405, -5.8135, 30.974, -103.73, 220.03, -287.11, 210.4, -66.444),
    3: (-54.359, 0.17698, -0.28759, -0.87077, 14.187, -79.571, 241.74, -419.81, 389.32, -150.23),
    4: (32.6711, -0.20442, -0.20544, -1.0966, 22.093, -139.96, 452.52, -819.94, 791.38, -319.6),
    5: (-99.0, 0.00887, -1.8524, 9.733, -29.595, 56.336, -66.48, 46.678, -17.604, 2.6892),
    6: (8.4301, 0.14032, -1.9979, 8.5963, -22.68, 38.477, -41.22, 26.898, -9.769, 1.5157),
    7: (0.4708, 0.076611, -0.65097, 0.56294, 0.29859, -0.90601, 0.62542, -0.14173, 0.0, 0.0),
    8: (9.3461, 0.1869, -0.37776, -0.67705, 2.3708, -2.587, 1.4088, -0.38337, 0.036517, 0.0019884),
    9: (-3.8617, 0.022595, 0.067838, -0.66096, 1.2246, -1.0055, 0.44832, -0.11386, 0.015611, -0.00090278),
    10: (-0.07, 0.2474, -0.94729, 1.7101, -1.79, 1.1564, -0.46183, 0.11115, -0.014825, 0.00084552),
    11: (-2.5293, -0.29747, 0.27424, -0.17579, 0.077955, -0.02413, 0.0051328, -0.00071335, 5.7985e-05, -2.0765e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1906, None),  # 1
    (1.4178, 0.4644, 1.55),
    (3.4725, 0.379, None),
    (-6.7613, 0.24, 1.67),
    (13.5276, 0.0604, None),  # 5
    (16.8509, 0.712, 1.55),
    (-2.595, 0.1763, None),
    (-4.6398, 0.4743, 1.55),
    (-0.9596, 0.3596, None),
    (-1.8171, 0.357, 1.55),  # 10
    (1.3967, 0.3893, None),
    (0.0, 0.11, 1.52),
    (0.0, 0.3548, None),  # 13
]


def build(table, distance=1e10, first=1):
    """first: number of the first row in the lens."""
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
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)], first=6))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)], first=8))
radius, thickness, index = ROWS[9]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[10][0], 0.0, None)], first=10))
print(json.dumps(out))
