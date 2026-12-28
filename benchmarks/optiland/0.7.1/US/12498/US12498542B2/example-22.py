"""US12498542B2/example-22: wide-angle lens, 13 elements, 14.03 mm, f/2.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 14.03 / 2.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (61.6697, 1.371, (1.8061, 33.27)),  # 1
    (22.8102, 5.1694, None),
    (32.8022, 1.2542, (1.497, 81.61)),
    (12.9381, 12.2963, None),
    (-30.7584, 1.3648, (1.497, 81.61)),  # 5
    (18.2376, 7.9311, (1.6134, 44.27)),
    (-24.0956, 0.8969, None),
    (-18.4051, 2.2303, (1.4971, 81.56)),
    (-1538.0001, 1.3094, None),
    (-764.5954, 5.0542, (1.55032, 75.5)),  # 10
    (-20.5859, 1.9309, None),
    (INF, 0.6832, None),  # 12: stop
    (-45.5809, 2.5617, (1.497, 81.61)),
    (-17.083, 0.2601, None),
    (39.077, 5.625, (1.55332, 71.68)),  # 15
    (-22.8042, 0.1013, None),
    (-47.3977, 1.0602, (1.69895, 30.05)),
    (88.1307, 0.1914, None),
    (57.8963, 5.1431, (1.497, 81.61)),
    (-18.7891, 1.0557, (1.64769, 33.84)),  # 20
    (-106.0861, 0.2024, None),
    (1828.8469, 1.0016, (1.8061, 40.73)),
    (29.834, 6.7443, None),
    (45.1373, 7.1983, (1.497, 81.61)),
    (-547.3601, 13.1759, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    8: (0.0, 5.9952043e-16, 9.1410533e-05, -9.9228389e-05, 3.745669e-05, -7.750927e-06, 1.0086862e-06, -7.3239213e-08, -7.5423232e-10, 8.1720996e-10, -7.3260893e-11, -8.6667532e-14, 4.2309007e-13, -2.0141351e-14, -6.8662911e-16, 7.3793734e-17, -5.8593945e-19, -8.2111067e-20, 1.9090657e-21),
    9: (0.0, 8.4025668e-19, 7.1792174e-05, -5.5460945e-06, 1.6201378e-06, 2.7642392e-07, -4.7353843e-08, -2.099429e-09, 5.4520625e-10, 9.6171314e-12, -3.4559141e-12, -2.7584117e-14, 1.3003172e-14, 4.8289023e-17, -2.8926033e-17, -4.7388261e-20, 3.5170643e-20, 2.0037595e-23, -1.8029619e-23),
    15: (0.0, -2.2551405e-18, -2.7974362e-05, -9.4617945e-06, 1.1877916e-06, 9.7780036e-08, -3.1385285e-08, -5.142829e-10, 4.659864e-10, -5.5442933e-12, -3.6543335e-12, 6.9650265e-14, 1.6089183e-14, -3.1787697e-16, -4.0032472e-17, 6.8940019e-19, 5.2103373e-20, -5.9335748e-22, -2.7023669e-23),
    16: (0.0, -1.7347235e-19, -5.4345474e-05, -1.1838783e-05, 1.0459218e-06, 3.4078785e-07, -3.5678185e-08, -4.6845736e-09, 6.0676443e-10, 3.4857315e-11, -5.4350458e-12, -1.6631594e-13, 2.8370761e-14, 5.0317459e-16, -8.8054179e-17, -8.7223034e-19, 1.5186516e-19, 6.560344e-22, -1.1247014e-22),
    22: (0.0, 2.2700483e-20, -6.0483323e-05, 7.3307199e-06, 1.5094928e-06, -7.8060212e-08, -1.4769523e-08, 4.3843629e-10, 4.6310261e-11, -1.4947814e-12, 2.0596182e-13, 2.9004924e-15, -2.1601485e-15, -2.6120552e-18, 7.2218605e-18, 5.0044477e-23, -1.1172113e-20, 1.0542324e-24, 6.7508314e-24),
    23: (0.0, 5.4210109e-20, 3.0835006e-05, -2.0587118e-06, 1.3639661e-06, 7.4219438e-08, -2.4847238e-08, -9.7957956e-10, 1.9658709e-10, 6.585501e-12, -8.874899e-13, -2.5546294e-14, 2.439202e-15, 5.778872e-17, -4.0521074e-18, -7.0842463e-20, 3.7562276e-21, 3.6385308e-23, -1.4992952e-24),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12498542B2/example-22")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
