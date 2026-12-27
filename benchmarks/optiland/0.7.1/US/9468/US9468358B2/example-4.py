"""US9468358B2/example-4: wide-angle lens, 2 elements, 1.008 mm, f/4.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.008 / 4.04

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, 0.5209, (1.56864, 58.62)),  # 1
    (0.3892, 0.34, None),
    (INF, 0.0795, None),  # 3: stop
    (0.7839, 0.7653, (1.53389, 55.96)),
    (-0.7071, 0.1447, None),  # 5
    (INF, 0.7235, (1.51633, 64.14)),
    (INF, 0.5722, None),
    (INF, 1.0129, (1.51633, 64.14)),
    (INF, -0.053488, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.0, -2.8203709e-01, -8.1315719e-03, -3.6455468e+00, -3.1698789e+00, 1.2250494e+01, -1.2273799e+02, 2.0650617e+02, 6.3856719e+02, -2.5809855e+03, -6.6479736e+03, 5.4763754e+04, -1.1808508e+05, 8.9963878e+04),
    4: (0.0, -1.122236e+00, 3.1488933e+01, -4.9575855e+02, 4.7357288e+03, -2.2028688e+04, -1.7348543e+04, 8.2009226e+05, -4.463606e+06, 9.4871533e+06, 5.5582718e+06, -7.113317e+07, 1.3813977e+08, -9.2344015e+07),
    5: (-0.68446242, 7.5408886e-01, -1.370527e+01, 1.989168e+02, -1.3696274e+03, 4.1806024e+03, 2.228063e+03, -5.282977e+04, 1.0873088e+05, 1.978676e+05, -1.347147e+06, 2.7437701e+06, -2.6764687e+06, 1.062952e+06),
}  # fmt: skip

ELEMENTS = {1: 1}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9468358B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 5, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[4:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
