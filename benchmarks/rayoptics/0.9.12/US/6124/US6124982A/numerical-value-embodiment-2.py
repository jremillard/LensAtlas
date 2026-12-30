"""Zoom lens, 26 elements, 5.5 to 46.75 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.27  # no value depends on it

POSITIONS = {  # d17, d26, d29, d50
    1: (0.69, 40.24, 1.0, 8.004108),
    2: (14.38, 24.1, 3.44, 8.013544),
    3: (21.83, 15.34, 4.75, 8.008455),
    4: (35.99, 3.8, 2.14, 8.004446),
    5: (36.84, 3.99, 1.1, 8.005339),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (2.23, 6.085e-07, -2.254e-10, 1.616e-13, -6.431e-17),
    16: (-0.01901, -2.116e-07, -1.366e-10, -2.652e-14, -2.143e-16),
}  # fmt: skip


def rows(d17, d26, d29, d50):
    """Surfaces 1 to 50: radius (0 is flat), thickness, index."""
    return [
        (97.068, 2.5, 1.77621),  # 1
        (33.932, 18.98, None),
        (-665.567, 2.0, 1.69979),
        (80.425, 9.76, None),
        (-136.818, 2.0, 1.69979),  # 5
        (184.824, 0.2, None),
        (94.236, 9.13, 1.81265),
        (-138.818, 1.22, None),
        (3090.86, 6.08, 1.49845),
        (-91.089, 10.06, None),  # 10
        (-417.889, 2.0, 1.81264),
        (46.33, 11.55, 1.49845),
        (-222.307, 0.2, None),
        (81.468, 12.72, 1.6052),
        (-74.895, 0.2, None),  # 15
        (45.554, 5.81, 1.73234),
        (98.609, d17, None),
        (35.274, 0.8, 1.88814),
        (13.894, 5.07, None),
        (-52.577, 3.38, 1.79191),  # 20
        (-13.945, 0.8, 1.82017),
        (32.43, 2.47, None),
        (25.717, 4.36, 1.62409),
        (-26.59, 0.38, None),
        (-22.907, 0.8, 1.83945),  # 25
        (-272.68, d26, None),
        (-27.753, 0.8, 1.77621),
        (70.696, 2.53, 1.85501),
        (-194.277, d29, None),
        (0.0, 1.2, None),  # 30
        (-329.251, 3.85, 1.52032),
        (-33.663, 0.15, None),
        (109.721, 3.58, 1.50349),
        (-67.095, 0.15, None),
        (48.472, 6.76, 1.50349),  # 35
        (-32.464, 1.2, 1.82017),
        (-305.379, 30.0, None),
        (81.431, 4.96, 1.51825),
        (-42.735, 0.15, None),
        (-133.745, 1.2, 1.88814),  # 40
        (22.914, 5.85, 1.51825),
        (-473.752, 0.15, None),
        (273.136, 6.04, 1.55099),
        (-22.885, 1.2, 1.81265),
        (-66.89, 0.15, None),  # 45
        (41.727, 5.09, 1.58482),
        (-72.688, 5.0, None),
        (0.0, 30.0, 1.60718),
        (0.0, 16.2, 1.51825),
        (0.0, d50, None),  # 50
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
print(json.dumps(out))
