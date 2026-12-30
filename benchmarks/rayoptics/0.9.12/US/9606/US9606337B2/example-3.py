"""Zoom lens, 31 elements, 8.69 to 895.06 mm, f/1.76 to 4.64. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 0.43  # no value depends on it

POSITIONS = {  # d10, d20, d22, d30
    1: (2.0564, 292.3116, 1.1659, 3.5498),
    2: (178.6194, 37.5494, 9.3749, 73.5399),
    3: (184.7805, 2.9266, 1.1694, 110.2071),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 1.5986805e-06, 6.2257478e-11, -1.1157694e-13, 5.4339717e-16),
    22: (0.0, 6.3959084e-08, 3.1977885e-12, 6.8145266e-15, -2.4409123e-18),
    26: (0.0, -3.0646162e-07, -6.8530435e-12, 5.0409987e-15, -1.8612932e-18),
}  # fmt: skip


def rows(d10, d20, d22, d30):
    """Surfaces 1 to 60: radius (0 is flat), thickness, index."""
    return [
        (3401.6455, 4.4, 1.834),  # 1
        (351.0096, 1.8868, None),
        (342.2938, 25.8399, 1.43387),
        (-617.1126, 27.5208, None),
        (376.1863, 18.8689, 1.43387),  # 5
        (-1480.7062, 0.12, None),
        (231.2856, 19.246, 1.43387),
        (989.5463, 2.0149, None),
        (197.6466, 13.4721, 1.497),
        (375.6095, d10, None),  # 10
        (0.0, 3.0, 2.00069),
        (117.2892, 4.6982, None),
        (-94.153, 1.7, 2.001),
        (62.7238, 6.3333, None),
        (-68.8577, 1.7, 2.001),  # 15
        (82.7458, 7.1864, 1.80809),
        (-83.6047, 0.12, None),
        (203.18, 11.2541, 1.80809),
        (-36.9251, 1.7, 1.816),
        (1365.5915, d20, None),  # 20
        (241.0954, 7.8946, 1.59282),
        (-241.6904, d22, None),
        (103.8609, 15.7378, 1.43875),
        (-143.9534, 2.0, 1.5927),
        (-204.8217, 0.1201, None),  # 25
        (288.8799, 5.1397, 1.43875),
        (-602.9309, 0.12, None),
        (148.1149, 2.0, 1.71736),
        (61.8772, 14.4753, 1.43875),
        (-435.0225, d30, None),  # 30
        (0.0, 5.1564, None),
        (-110.6957, 1.5, 1.7725),
        (56.7314, 0.1198, None),
        (44.3333, 4.8711, 1.80518),
        (303.5707, 1.8584, None),  # 35
        (-109.1693, 1.5, 1.48749),
        (112.1803, 7.6633, None),
        (-86.9018, 1.8, 1.804),
        (53.6132, 6.4361, 1.80518),
        (-72.8379, 1.2686, None),  # 40
        (-46.5273, 3.3491, 2.00069),
        (801.7665, 6.5335, 1.51633),
        (-41.5451, 0.12, None),
        (-624.9701, 16.7392, 1.5927),
        (-160.0078, 7.1806, None),  # 45
        (-556.3538, 4.1093, 1.76182),
        (-78.7616, 0.125, None),
        (281.5288, 4.7676, 1.883),
        (51.2333, 0.1377, None),
        (46.8988, 8.169, 1.51633),  # 50
        (-67.6554, 0.1198, None),
        (65.7102, 7.2583, 1.48749),
        (-49.7664, 5.0, 2.001),
        (1098.4109, 7.7546, 1.51633),
        (-77.0153, 0.2498, None),  # 55
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, None),
        (0.0, 33.0, 1.60863),
        (0.0, 13.2, 1.51633),
        (0.0, 17.3402, None),  # 60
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
