"""US11307385B2/embodiment-4: four-element wide-angle lens. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618
OBJECT = 400.0
EPD = 0.92 / 2.06

L1 = (1.545, 56.1)
L2 = (1.584, 28.2)
L3 = (1.544, 56.0)
L4 = (1.68, 18.4)

ROWS = [  # radius, thickness, glass, k, A4 to A16
    (-1.109, 0.263, L1, -13.473, 7.7894e-01, -1.0343e+00, 1.1076e+00, -6.9955e-01, 2.3139e-01, -9.6487e-03, -1.4488e-02),
    (-2.498, 0.824, None, -38.63, 1.4909e+00, -2.4302e+00, 7.3277e+00, -2.3622e+01, 5.3906e+01, -6.1455e+01, 2.5594e+01),
    (INF, 0.062, None),
    (168.308, 0.222, L2, -22.051, -2.2211e+00, 1.0964e+01, -1.2713e+02, 5.7042e+02, -1.5514e+03, 0, 0),
    (1.413, 0.068, None, 0.44821, -3.8818e+00, 1.1926e+01, -5.7363e+00, -3.827e+02, 2.0656e+03, -3.5971e+03, 0),
    (0.667, 0.752, L3, -2.6281, -1.3091e+00, 7.9983e+00, -2.9651e+01, 5.9436e+01, -4.8599e+01, 0, 0),
    (-0.426, -0.224, None, -5.7027, -1.2081e+00, 9.2416e-01, 1.7223e+01, -9.1033e+01, 1.8832e+02, -1.4289e+02, 0),
    (INF, 0.254, None),
    (8.318, 0.313, L4, -90, 1.7782e+00, -3.361e+01, 2.2332e+02, -9.3864e+02, 2.3179e+03, -2.9644e+03, 1.4911e+03),
    (0.591, 0.43, None, -6.947, -3.7501e-02, -3.8623e+00, 1.848e+01, -4.8676e+01, 7.6874e+01, -6.5302e+01, 2.2511e+01),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.201, None),
]  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


def build(rows, stop, epd, distance=INF):
    lens = Optic("US11307385B2/embodiment-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass, *shape) in enumerate(rows, start=1):
        extra = {}
        if shape:
            conic, *terms = shape
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {"f": value(build(ROWS, 3, EPD, OBJECT).paraxial.f2())}
for number, first in enumerate((0, 3, 5, 8), start=1):  # position in ROWS
    element = build(ROWS[first : first + 2], 1, 0.1)
    out[f"f_element{number}"] = value(element.paraxial.f2())
print(json.dumps(out))
