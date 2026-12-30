"""Projection zoom lens, 20 elements, 8.05 to 8.121 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13  # not given in the patent
EPD = 0.4  # no value depends on it

POSITIONS = {  # d2, d6, d8, d12
    1: (14.486, 30.021, 7.109, 46.0),
    2: (14.96, 30.207, 7.095, 45.354),
    3: (13.867, 29.774, 7.124, 46.851),
}

ASPHERES = {  # surface: K, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    1: (-42.8278, 0.00299151, 5.24169e-05, 1.82608e-06, -5.7329e-08, 3.90383e-10, 4.27347e-12, -2.58363e-14, -2.62138e-16, -1.06813e-18, -2.97584e-21, 1.91419e-23, 3.91878e-24, 7.17515e-26, -2.97684e-28, 1.21262e-30, -4.09559e-32, -3.97769e-34, -1.04966e-35, 1.69472e-38),
    2: (3.2515, 0.00622393, 0.000174702, -1.40927e-07, -9.18305e-09, -9.27421e-11, -8.33616e-12, -1.61154e-13, -2.02369e-15, -1.66129e-17, 2.4616e-20, 6.3368e-21, 1.86473e-22, 3.61798e-24, 5.2352e-26, 6.76081e-28, 5.51894e-30, -5.34921e-32, -4.81208e-33, -1.73599e-34),
    15: (33.9909, 0.0, 0.0, -5.52224e-06, 0.0, -7.90378e-09, 0.0, -1.00488e-11, 0.0, -4.60473e-14, 0.0, 2.41467e-17, 0.0, 2.89333e-26, 0.0, 9.89186e-22, 0.0, -1.02945e-23, 0.0, 1.37138e-26),
    16: (-0.1016, 0.0, 0.0, 2.57922e-07, 0.0, 1.70243e-09, 0.0, -1.36608e-11, 0.0, 1.26104e-14, 0.0, 3.16673e-17, 0.0, 2.89333e-26, 0.0, 4.59111e-21, 0.0, -4.87339e-23, 0.0, 9.61349e-26),
    23: (41.0, 0.0, 0.0, 3.69652e-07, 0.0, -1.46599e-09, 0.0, -2.60121e-13, 0.0, 3.65397e-16, 0.0, 1.12677e-19, 0.0, -9.80852e-23, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    24: (-1.5478, 0.0, 0.0, 3.20852e-06, 0.0, -2.82889e-09, 0.0, 3.10088e-13, 0.0, 3.01709e-16, 0.0, 6.96237e-21, 0.0, -4.8602e-23, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    27: (-5.908, 0.0, 0.0, 1.18426e-05, 0.0, -8.18472e-09, 0.0, 4.38177e-12, 0.0, -1.72338e-15, 0.0, -4.53844e-20, 0.0, 1.72979e-36, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    28: (-0.4736, 0.0, 0.0, 1.1068e-05, 0.0, -6.35575e-09, 0.0, 2.07672e-12, 0.0, -1.53928e-15, 0.0, 6.13103e-20, 0.0, -5.3096e-37, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d6, d8, d12):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-75.2755, 5.3, 1.5094),  # 1
        (116.611, d2, None),
        (60.308, 3.5, 1.83481),
        (29.748, 15.933, None),
        (56.986, 3.2, 1.83481),  # 5
        (23.377, d6, None),
        (-28.023, 3.2, 1.83481),
        (-274.34, d8, None),
        (-120.439, 14.27, 1.8061),
        (-43.472, 0.2, None),  # 10
        (133.02, 10.02, 1.804),
        (-132.613, d12, None),
        (30.098, 9.37, 1.497),
        (-133.237, 0.757, None),
        (113.136, 2.47, 1.8061),  # 15
        (25.392, 4.393, None),
        (43.645, 16.06, 1.437),
        (-24.715, 0.2, None),
        (-27.4333, 1.7, 1.90366),
        (110.97, 0.2, None),  # 20
        (75.198, 12.3, 1.437),
        (-38.205, 53.0, None),
        (390.257, 11.07, 1.58313),
        (-63.982, 70.573, None),
        (115.399, 9.66, 1.92286),  # 25
        (-2450.857, 75.0, None),
        (71.286, 3.8, 1.58313),
        (40.35, 9.215, None),
        (821.032, 4.49, 1.85548),
        (-116.494, 52.433, None),  # 30
        (87.47, 7.44, 1.497),
        (-54.659, 0.2, None),
        (90.47, 4.46, 1.497),
        (-157.905, 1.344, None),
        (-72.58, 1.7, 1.71736),  # 35
        (46.538, 2.094, None),
        (120.995, 3.98, 1.59282),
        (-118.57, 41.642, None),
        (744.044, 6.62, 1.92286),
        (-74.334, 8.0, None),  # 40
        (0.0, 44.747, 1.51633),
        (0.0, 7.829, None),  # 42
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
                coefs=[0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f_1"] = abs(focal_length(lens))
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = abs(focal_length(lens))
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = abs(focal_length(lens))
out["f_rear"] = None  # this program cannot calculate it
print(json.dumps(out))
