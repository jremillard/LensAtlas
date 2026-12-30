"""Lithography lens for 193 nm, NA 0.65, 4 times smaller, example 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 193.0  # nm
STOP = 20
EPD = 1.0  # no value depends on it
DISTANCE = 94.777  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    7: (0.6495603, 3.625859e-08, 1.741255e-13, -1.414452e-17, 1.744975e-20, 4.363123e-25, 9.563679e-28, -1.965524e-33),
    8: (0.0, 6.098222e-09, -2.569543e-12, 2.22599e-16, 8.493683e-20, 7.645759e-24, -5.447221e-28, -7.558589e-32),
    9: (0.0, -5.436344e-08, 1.105804e-11, 5.6673e-15, -3.480729e-19, -1.50162e-22, 3.54545e-28, 1.529071e-30),
    10: (0.8962335, 3.597303e-08, 1.251516e-11, 5.836732e-15, 1.516663e-20, -2.368293e-22, 1.602413e-26, -1.126581e-29),
    18: (0.238481, 1.556881e-08, 1.578934e-13, -7.37186e-19, 1.581607e-22, -1.625511e-26, 8.891181e-31, -1.806298e-35),
    23: (0.05623844, -1.32018e-08, -4.292778e-13, -8.709804e-18, -3.927143e-23, -6.738671e-27, 2.324125e-31, -7.43207e-36),
    29: (0.0, -5.31806e-08, 5.31537e-12, 4.059718e-16, -3.209372e-20, -6.309136e-24, 1.135376e-27, -5.838246e-32),
    30: (0.0, -2.730145e-08, 6.579062e-12, 7.288556e-17, -3.648637e-19, 8.493168e-23, -9.227818e-27, 4.009184e-31),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-211.935, 25.002, 1.5602),  # 1
    (-274.973, 34.686, None),
    (921.019, 19.213, 1.5602),
    (-878.587, 1.375, None),
    (310.87, 29.825, 1.5602),  # 5
    (-410.625, 1.0, None),
    (162.868, 29.679, 1.5602),
    (719.157, 37.255, None),
    (-694.335, 8.0, 1.5602),
    (151.022, 45.485, None),  # 10
    (-212.339, 10.002, 1.5602),
    (510.246, 34.725, None),
    (-64.375, 8.0, 1.5602),
    (278.092, 60.268, None),
    (1463.988, 43.61, 1.5602),  # 15
    (-189.7, 1.0, None),
    (5371.657, 28.376, 1.5602),
    (-313.325, 3.649, None),
    (312.645, 39.189, 1.5602),
    (306.13, 112.761, None),  # 20
    (386.134, 42.57, 1.5602),
    (-1353.684, 65.759, None),
    (210.713, 45.92, 1.5602),
    (-7100.101, 3.172, None),
    (161.697, 40.777, 1.5602),  # 25
    (672.543, 24.705, None),
    (-2434.07, 10.0, 1.5602),
    (257.881, 1.113, None),
    (203.124, 37.891, 1.5602),
    (2059.555, 60.216, None),  # 30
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = abs(magnification(lens))
out["image"] = focus(lens)
out["na_image"] = None  # this program cannot calculate it
print(json.dumps(out))
