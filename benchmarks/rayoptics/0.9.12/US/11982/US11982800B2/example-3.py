"""Wide projection zoom with an intermediate image, 4.15 to 4.44 mm, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 43
EPD = 0.21  # no value depends on it
DISTANCE = 900.0  # of the object

POSITIONS = {  # d32, d38, d47, d49, d57
    1: (61.2214, 2.0006, 4.2432, 2.0, 1.0),
    2: (54.2023, 9.0197, 3.4482, 2.7948, 1.0),
    3: (48.2602, 14.9618, 2.6979, 3.5452, 1.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 5.19763e-06, -6.75733e-08, 4.18012e-12, 0.0),
    8: (-0.763598, 1.18447e-05, -1.39962e-07, -7.13018e-10, 1.87538e-12),
    19: (0.0, 1.08134e-05, -7.71514e-08, -2.05883e-11, 3.01391e-13),
    20: (0.0, 2.44198e-05, 3.33154e-09, -1.3142e-10, 4.3194e-13),
    29: (0.0, 7.19251e-05, -1.2853e-07, 3.1938e-11, 0.0),
    30: (0.0, 1.13193e-05, -1.01109e-07, 2.22287e-11, 0.0),
}  # fmt: skip


def rows(d32, d38, d47, d49, d57):
    """Surfaces 1 to 57: radius (0 is flat), thickness, index."""
    return [
        (67.729, 4.5, 1.90766),  # 1
        (48.231, 20.2656, None),
        (296.9653, 3.7942, 1.487),
        (757.8456, 1.2, None),
        (80.3791, 2.5, 1.65513),  # 5
        (22.8909, 3.8141, None),
        (23.3616, 3.2, 1.80835),
        (11.4725, 9.7935, None),
        (25.4655, 6.8165, 1.6861),
        (-492.6584, 1.1733, None),  # 10
        (-65.8378, 15.6115, 1.618),
        (-50.509, 0.234, None),
        (44.6056, 6.5558, 1.497),
        (-33.4891, 1.0944, None),
        (-25.1197, 1.0, 1.86966),  # 15
        (74.5579, 0.2, None),
        (73.0931, 10.6555, 1.497),
        (-23.2168, 0.2, None),
        (-30.9438, 4.6273, 1.68948),
        (-21.7897, 6.4027, None),  # 20
        (114.8409, 10.7584, 1.497),
        (-72.5906, 0.3306, None),
        (63.4811, 8.8051, 1.92286),
        (2710.3701, 0.2, None),
        (29.3908, 8.6956, 1.92286),  # 25
        (49.2428, 13.6036, None),
        (-54.0792, 3.4983, 1.80809),
        (36.3177, 3.2061, None),
        (-158.358, 3.0, 1.68948),
        (22.6139, 32.5201, None),  # 30
        (-96.7384, 12.7458, 1.83481),
        (-39.3282, d32, None),
        (141.2299, 5.9625, 1.8061),
        (-295.754, 43.3788, None),
        (-40.4355, 1.5, 1.73605),  # 35
        (57.3963, 3.0409, None),
        (71.0555, 7.8548, 1.55032),
        (-33.5881, d38, None),
        (26.3753, 4.849, 1.5927),
        (64.5688, 0.2005, None),  # 40
        (27.8935, 1.5, 1.56386),
        (18.8368, 5.0803, None),
        (0.0, 23.7179, None),
        (-25.7856, 1.0, 1.738),
        (128.9446, 0.2004, None),  # 45
        (116.7801, 7.1573, 1.437),
        (-28.608, d47, None),
        (46.8587, 7.7216, 1.497),
        (-58.8381, d49, None),
        (35.6956, 1.5, 1.738),  # 50
        (23.3163, 3.7047, None),
        (27.5351, 8.4293, 1.437),
        (-183.4736, 12.7348, None),
        (0.0, 25.0, 1.58913),
        (0.0, 1.0, None),  # 55
        (0.0, 3.0, 1.50847),
        (0.0, d57, None),  # 57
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=DISTANCE)
out["image_3"] = focus(lens)
print(json.dumps(out))
