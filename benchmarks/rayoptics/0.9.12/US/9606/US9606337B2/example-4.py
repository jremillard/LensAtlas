"""Zoom lens, 31 elements, 8.7 to 895.61 mm, f/1.76 to 4.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (2.1086, 291.6237, 1.3061, 3.4557),
    2: (177.7359, 38.6921, 7.9976, 74.0685),
    3: (184.169, 3.9214, 1.2115, 109.1921),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.3194362e-06, 1.331761e-11, -8.9925908e-14, 3.8898545e-16),
    22: (0.0, 6.8431721e-08, 4.8482742e-12, 5.1835631e-15, -2.0010737e-18),
    26: (0.0, -2.8198033e-07, -3.5252768e-12, 4.862634e-15, -1.7363734e-18),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 60: radius (0 is flat), thickness, index."""
    return [
        (1679.11, 4.4, 1.834),  # 1
        (323.2462, 2.1707, None),
        (321.3557, 24.679, 1.43387),
        (-828.028, 27.249, None),
        (352.4307, 20.0371, 1.43387),  # 5
        (-1393.8728, 0.12, None),
        (233.7836, 19.9742, 1.43387),
        (1239.6399, 2.0233, None),
        (191.8374, 13.2536, 1.43875),
        (362.1349, d10, None),  # 10
        (0.0, 2.8, 1.90366),
        (95.4551, 5.0181, None),
        (-102.2722, 1.7, 2.001),
        (66.9714, 5.7917, None),
        (-84.4146, 1.7, 1.95375),  # 15
        (74.4191, 6.4634, 1.80809),
        (-125.257, 0.12, None),
        (185.4507, 10.3561, 1.80809),
        (-39.1655, 1.7, 1.816),
        (741.0835, d20, None),  # 20
        (269.0722, 8.9958, 1.59282),
        (-188.5005, d22, None),
        (116.4083, 15.0789, 1.43875),
        (-135.138, 2.0, 1.5927),
        (-287.6064, 0.12, None),  # 25
        (213.3535, 8.5372, 1.43875),
        (-251.2973, 0.12, None),
        (168.6295, 2.0, 1.8),
        (73.6693, 12.7294, 1.43875),
        (-428.1421, d30, None),  # 30
        (0.0, 4.9792, None),
        (-82.8526, 1.5, 1.7725),
        (60.4349, 0.12, None),
        (46.7397, 4.4559, 1.80518),
        (239.1245, 1.7843, None),  # 35
        (-169.3235, 1.5, 1.48749),
        (124.7963, 7.3306, None),
        (-112.3956, 1.8, 1.804),
        (68.0092, 5.6901, 1.80518),
        (-106.0694, 3.4248, None),  # 40
        (-46.7496, 2.0697, 2.001),
        (604.2903, 6.8791, 1.51823),
        (-38.1164, 0.12, None),
        (343.5738, 16.1609, 1.5927),
        (-197.5591, 6.7359, None),  # 45
        (731.7887, 8.0239, 1.68893),
        (-89.432, 0.12, None),
        (167.4929, 8.644, 1.95375),
        (45.9661, 0.6474, None),
        (44.0296, 8.5238, 1.51742),  # 50
        (-76.8135, 0.12, None),
        (78.2551, 6.9794, 1.48749),
        (-51.5314, 1.9338, 2.001),
        (-500.0, 3.5006, 1.51823),
        (-82.1615, 0.2498, None),  # 55
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 33.0, 1.60863),
        (0.0, 13.2, 1.51633),
        (0.0, 17.8326, None),  # 60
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
