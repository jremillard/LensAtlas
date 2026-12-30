"""Lithography lens for 157 nm with four mirrors, 4 times smaller, NA 0.845. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 157.6  # nm
STOP = 39
EPD = 1.0  # no value depends on it
DISTANCE = 60.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (0.0, 2.69991e-08, -5.10706e-13, 1.10177e-17, -1.23713e-22),
    19: (0.0, 1.2143e-08, -1.46728e-13, 1.26272e-19, 8.94134e-24),
    26: (0.0, 6.91903e-08, 1.02075e-12, 9.83473e-17, 1.17306e-21),
    34: (0.0, 9.93275e-08, 2.4038e-12, 3.01051e-17, -2.15154e-21),
    39: (0.0, -1.40256e-07, -7.85178e-12, -3.23968e-16, -1.50679e-20),
    44: (0.0, -1.003e-07, 1.14834e-11, -3.84285e-16, -1.39887e-21),
    48: (0.0, 2.00382e-07, -7.94777e-12, 3.61073e-15, -1.38717e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (991.47248, 28.195143, 1.56),  # 1
    (-267.50588, 192.86633, None),
    (-212.01226, 15.0, 1.56),
    (-359.05656, 7.43838, None),
    (-274.13902, -7.43838, "mirror"),  # 5
    (-359.05656, -15.0, 1.56),
    (-212.01226, -162.86633, None),
    (-2397.49986, 215.30471, "mirror"),
    (480.51853, 46.865206, 1.56),
    (-546.66851, 1.0, None),  # 10
    (379.33588, 44.717026, 1.56),
    (-630.25132, 422.571113, None),
    (-1860.74365, -369.081141, "mirror"),
    (136.07113, -15.0, 1.56),
    (388.51075, -8.489972, None),  # 15
    (269.57337, 8.489972, "mirror"),
    (388.51075, 15.0, 1.56),
    (136.07113, 399.081141, None),
    (-368.26543, 30.0, 1.56),
    (-253.70093, 1.0, None),  # 20
    (-2467.7384, 30.0, 1.56),
    (-400.60099, 68.350972, None),
    (171.28983, 44.279149, 1.56),
    (-3312.88121, 44.77, None),
    (-448.65736, 20.0, 1.56),  # 25
    (168.02309, 10.0, None),
    (170.42305, 25.208415, 1.56),
    (769.81302, 99.804041, None),
    (-1652.36364, 20.0, 1.56),
    (132.90519, 15.026016, None),  # 30
    (530.9862, 70.0, 1.56),
    (452.64324, 1.0, None),
    (177.34168, 25.0, 1.56),
    (415.6635, 1.0, None),
    (138.37477, 47.565338, 1.56),  # 35
    (-654.96909, 10.0, None),
    (-2112.93849, 34.994222, 1.56),
    (-411.84982, 16.215559, None),
    (-4467.59569, 16.0, 1.56),
    (568.03899, 1.0, None),  # 40
    (359.65731, 20.527531, 1.56),
    (-5233.89502, 5.0, None),
    (146.1936, 42.262782, 1.56),
    (-225.18468, 5.392886, None),
    (-155.97378, 15.0, 1.56),  # 45
    (-257.64593, 1.0, None),
    (87.50795, 24.651827, 1.56),
    (221.10625, 1.0, None),
    (83.17065, 29.222819, 1.56),
    (263.21163, 4.0, None),  # 50
    (149.89321, 16.010949, 1.56),
    (1461.12239, 6.0, None),  # 52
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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
