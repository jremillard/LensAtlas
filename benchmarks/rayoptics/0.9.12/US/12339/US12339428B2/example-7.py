"""Zoom lens, 19 elements, 24.7 to 194 mm, f/4.12 to 6.68. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d21, d27, d30, d34
    1: (1.5, 17.116, 7.94167, 8.59873, 9.32368, 9.425623),
    2: (16.10146, 9.70503, 4.05851, 5.64789, 17.20284, 21.670538),
    3: (35.1675, 4.206, 2.07803, 5.81781, 18.29639, 38.002842),
    4: (51.29406, 1.5, 1.5, 1.5, 22.86408, 50.760028),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (1.0, -3.54713e-06, 8.39421e-09, 5.749e-12, -2.30186e-14),
    13: (0.0, -8.8861e-06, 8.60054e-10, 9.35296e-11, -8.32892e-13),
    15: (0.0, -1.25166e-05, 2.21212e-08, -2.03902e-10, 7.07567e-13),
    27: (0.0, 2.74577e-05, -5.57744e-08, 3.60461e-10, -1.20456e-12),
    30: (0.0, -6.49026e-06, 5.84808e-08, -3.26107e-10, 9.49542e-13),
}  # fmt: skip


def rows(d5, d13, d21, d27, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (164.3654, 2.0, 1.84666),  # 1
        (73.5155, 5.9893, 1.59319),
        (-2353.2843, 0.1, None),
        (72.1741, 4.8721, 1.721059),
        (384.7599, d5, None),  # 5
        (168.2036, 1.5, 1.883),
        (15.8326, 4.3451, None),
        (-82.6447, 1.5, 1.883),
        (46.2086, 0.1, None),
        (30.2898, 4.8789, 1.872769),  # 10
        (-32.6789, 0.7547, None),
        (-24.9555, 1.5, 1.883),
        (-2867.4336, d13, None),
        (0.0, 1.5, None),
        (24.151, 3.7103, 1.633994),  # 15
        (594.5882, 1.0, None),
        (70.2793, 1.5, 1.801392),
        (17.4502, 4.9253, 1.702987),
        (-111.3896, 1.2478, None),
        (-65.1233, 1.5, 1.743972),  # 20
        (0.0, d21, None),
        (132.6869, 3.6334, 1.49782),
        (-33.2203, 1.5, 1.871866),
        (-81.5274, 0.1, None),
        (26.2321, 1.5, 1.86966),  # 25
        (16.8448, 7.0033, 1.512954),
        (-36.7178, d27, None),
        (100.0646, 3.3139, 1.79118),
        (-60.0, 1.5, 1.85108),
        (35.0435, d30, None),  # 30
        (-19.8065, 1.5, 1.877404),
        (-36.0179, 0.1, None),
        (-118.6453, 3.6033, 1.755201),
        (-51.978, d34, None),  # 34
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
print(json.dumps(out))
