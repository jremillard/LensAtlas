"""Wide projection lens with intermediate picture. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 33  # not given in the patent
EPD = 0.25  # no value depends on it

POSITIONS = {  # d26, d29, d45, d51
    1: (93.65, 7.36, 2.0, 0.0192),
    2: (87.62, 9.23, 6.15, 0.0192),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21
    1: (-1.76148269, 8.6668561e-17, 0.0010869314, -0.0003328607, 5.1477438e-05, -4.5867198e-06, 2.2644783e-07, -3.6515232e-09, -2.356007e-10, 1.5061986e-11, -2.2875967e-13, -8.179133e-15, 3.8742477e-16, -3.2396815e-18, -1.341566e-19, 3.5405412e-21, -1.2430999e-23, -6.1887456e-25, 9.2885598e-27, -4.1553851e-29),
    2: (-1.034882007, 3.9705217e-16, 0.0014153363, -0.00051412219, 9.1183378e-05, -8.9528174e-06, 4.4072206e-07, -1.0583836e-09, -1.1019827e-09, 5.1126699e-11, -1.0899484e-14, -6.9585538e-14, 1.8760761e-15, 1.6846528e-17, -1.6200683e-18, 2.0396451e-20, 2.9828093e-22, -9.7923249e-24, 7.6444757e-26, -8.4257034e-29),
    23: (0.0, -1.3909136e-19, 7.2571693e-05, -4.8659103e-07, -4.7751309e-07, -1.4803374e-08, 7.5971993e-09, -6.3858096e-11, -6.745708e-11, 2.5118702e-12, 2.7954678e-13, -1.6580902e-14, -5.0578383e-16, 4.8437125e-17, 1.1324846e-19, -6.7254478e-20, 7.7677596e-22, 3.6211694e-23, -7.1191152e-25, 0.0),
    24: (0.0, 1.7150589e-19, 7.1963923e-05, 2.6761685e-06, -8.5421436e-07, -2.9328154e-09, 1.0663537e-08, -5.0532117e-10, -5.4477668e-11, 4.5296271e-12, 9.1346212e-14, -1.6291664e-14, 1.2409289e-16, 2.7419402e-17, -6.0461603e-19, -1.9033185e-20, 6.3773461e-22, 2.2406519e-24, -1.5294949e-25, 0.0),
}  # fmt: skip


def rows(d26, d29, d45, d51):
    """Surfaces 1 to 51: radius (0 is flat), thickness, index."""
    return [
        (-32.5278, 5.6, 1.53158),  # 1
        (-403.8257, 3.5954, None),
        (48.4465, 1.8, 1.7725),
        (23.3214, 5.1653, None),
        (35.1492, 1.25, 1.84666),  # 5
        (18.1194, 4.6972, None),
        (31.109, 1.1, 1.7725),
        (14.1635, 16.7517, None),
        (-19.918, 6.8585, 1.48749),
        (-72.3758, 0.4322, None),  # 10
        (-48.424, 7.5285, 1.51742),
        (-31.0219, 2.4325, None),
        (85.3382, 2.2644, 1.80518),
        (-385.6206, 1.7376, None),
        (0.0, 11.4429, 1.77249),  # 15
        (-57.8548, 42.5973, None),
        (54.5292, 10.0189, 1.497),
        (-29.8728, 1.3, 1.84666),
        (-100.5343, 3.6549, None),
        (0.0, 1.25, 1.84666),  # 20
        (28.8194, 15.6261, 1.59282),
        (-40.4906, 1.4661, None),
        (-52.7538, 4.0, 1.51633),
        (-40.4572, 34.7477, None),
        (76.3584, 7.2295, 1.92286),  # 25
        (-1280.4101, d26, None),
        (66.0453, 1.01, 1.89286),
        (21.8691, 8.4994, 1.9011),
        (-212.6916, d29, None),
        (45.1876, 0.9, 1.90366),  # 30
        (15.9063, 0.33, None),
        (16.4977, 5.4233, 1.51742),
        (-647.6009, 14.112, None),
        (89.0841, 3.7995, 1.497),
        (-24.9, 5.9439, None),  # 35
        (-33.2021, 1.0009, 1.74077),
        (-121.4231, 0.5109, None),
        (-49.8686, 2.7193, 1.91082),
        (-91.5106, 3.6109, None),
        (-22.8521, 1.0, 1.91082),  # 40
        (99.7481, 0.9583, None),
        (938.6417, 4.8994, 1.89286),
        (-32.2312, 1.2883, None),
        (89.5867, 6.3552, 1.497),
        (-31.8785, d45, None),  # 45
        (138.6809, 2.0208, 1.59551),
        (73.5993, 5.0608, 1.6516),
        (-83.6575, 12.72, None),
        (0.0, 23.0, 1.51633),
        (0.0, 3.0, 1.48749),  # 50
        (0.0, d51, None),  # 51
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
out["image_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["image_2"] = focus(lens)
print(json.dumps(out))
