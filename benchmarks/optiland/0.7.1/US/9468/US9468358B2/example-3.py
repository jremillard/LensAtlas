"""US9468358B2/example-3: wide-angle lens, 3 elements, 1.007 mm, f/4.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 1.007 / 4.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.7613, 0.4012, (1.6893, 53.06)),  # 1
    (0.5359, 0.3143, None),
    (INF, 0.0468, None),  # 3: stop
    (1.595, 0.6954, (1.53389, 55.96)),
    (-0.604, 0.2675, None),  # 5
    (4.813, 0.5617, (1.53389, 55.96)),
    (INF, 0.672, None),
    (INF, 0.9361, (1.51633, 64.14)),
    (INF, -0.06789, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (0.0, -3.1961217e-05, 1.1503303e+00, -1.0655965e-01, 2.1161106e-01, -2.3103888e+01, 1.7371588e+02, -2.2967349e+02, -2.4972943e+03, 1.7509356e+04, -3.1936225e+04, -1.0746938e+05, 6.5802228e+05, -1.281876e+06, 9.2016948e+05),
    4: (0.0, 3.1371977e-02, -3.3228165e-01, 7.5043741e-01, -5.0185465e-02, 1.6314402e+01, -1.7741537e+02, 2.9432503e+02, 3.3678056e+03, -7.5971787e+03, -3.164609e+05, 3.2444467e+06, -1.4457665e+07, 3.218621e+07, -2.9262433e+07),
    5: (-0.68446242, -1.2368432e-01, 3.0322143e+00, -4.1331675e+01, 3.714494e+02, -2.1432963e+03, 7.0813612e+03, -7.6903606e+03, -2.8185421e+04, 8.1875586e+04, 1.6906157e+05, -1.2472373e+06, 2.7007605e+06, -2.7563092e+06, 1.1287395e+06),
    6: (5.6843897, -1.2386599e-01, 1.7935775e+00, -1.0551953e+01, 2.7602711e+01, 5.0718454e+01, -6.0202414e+02, 1.7612415e+03, -2.2101481e+03, 1.3052921e+03, -3.1067129e+03, 8.5032097e+03, -7.9261937e+03, 5.4012222e+02, 1.8125138e+03),
}  # fmt: skip

ELEMENTS = {1: 1}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9468358B2/example-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
# From surface 6, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[5:-1])
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
