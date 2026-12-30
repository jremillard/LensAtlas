"""Zoom lens, 23 elements, 14 to 40 mm, f/2.79 to 2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 30
EPD = 0.7  # no value depends on it

POSITIONS = {  # d17, d24, d29
    1: (2.12, 28.77, 9.84),
    2: (16.74, 21.5, 2.5),
    3: (27.74, 1.94, 11.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 1.91933e-06, -4.70684e-10, 6.55219e-13, -3.76088e-16, 1.08912e-19),
}  # fmt: skip


def rows(d17, d24, d29):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (87.37875, 2.5, 1.772499),  # 1
        (28.88694, 16.98926, None),
        (64.88511, 2.0, 1.772499),
        (32.36354, 18.2143, None),
        (-48.555, 2.0, 1.58913),  # 5
        (-186.15062, 1.48714, None),
        (76.6546, 5.53062, 1.92286),
        (241.814, 4.03316, None),
        (7501.56762, 8.03149, 1.48749),
        (-67.1595, 5.35422, None),  # 10
        (-698.61806, 2.0, 1.84666),
        (46.89772, 12.21675, 1.48749),
        (-125.77554, 0.15, None),
        (119.72338, 10.76171, 1.496999),
        (-58.25485, 0.15, None),  # 15
        (49.09423, 4.65563, 1.772499),
        (131.06687, d17, None),
        (940.40239, 1.2, 1.754998),
        (25.53204, 5.05489, None),
        (-153.78698, 1.2, 1.496999),  # 20
        (25.35392, 5.17918, 1.784696),
        (-807.42657, 3.34099, None),
        (-38.66629, 1.2, 1.834),
        (-269.84396, d24, None),
        (140.0175, 3.4753, 1.729157),  # 25
        (-94.64869, 0.2, None),
        (62.49173, 5.34354, 1.496999),
        (-42.49621, 1.4, 1.882997),
        (-134.42207, d29, None),
        (0.0, 10.66109, None),  # 30
        (5138.95284, 2.18185, 1.48749),
        (-168.46876, 1.00021, None),
        (-427.85124, 6.21515, 1.48749),
        (-46.03027, 1.99734, None),
        (-51.11294, 2.59067, 1.808095),  # 35
        (-25.91132, 1.2, 1.90366),
        (-71.49214, 9.10107, None),
        (120.70558, 3.67879, 1.51633),
        (-42.25532, 0.19915, None),
        (137.59124, 4.42921, 1.496999),  # 40
        (-27.95375, 1.2, 2.0033),
        (-412.5609, 40.89, None),  # 42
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
