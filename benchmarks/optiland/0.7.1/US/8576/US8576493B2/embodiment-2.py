"""US8576493B2/embodiment-2: six-element zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876
HALF_FIELD_1 = 35.8414

POSITIONS = {  # focal length, F-number, d4, d6, d13
    1: (17.033, 5.23582, 5.3449, 18.071, 28.112467),
    2: (23.4947, 6.02823, 6.0298, 9.4848, 34.361808),
    3: (32.6451, 7.26223, 5.6617, 3.1421, 43.209784),
}

ASPHERES = {  # K, A4, A6, A8, A10
    4: (0, 4.88473e-07, -1.09035e-07, 2.7708e-10, 2.39827e-13),
    6: (0, -3.736e-05, 1.02232e-06, -1.79321e-08, 1.26774e-10),
    8: (0, 9.13067e-05, 8.1933e-06, -1.76444e-08, 2.56729e-08),
    9: (0, 3.11191e-04, 8.11953e-06, 1.53909e-07, 3.19097e-08),
}


def rows(d4, d6, d13):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 13."""
    return [
        (145, 1.2, (1.72342, 38)),
        (15.6312, 8.5899, None),
        (49.7727, 3.6009, (1.6074, 27)),
        (-34.7329, d4, None),
        (-24.8576, 1, (1.5436, 56)),
        (65.5445, d6, None),
        (INF, 1.2, None),
        (9.5724, 2.4259, (1.58913, 61.3)),
        (-36.9841, 2.5738, None),
        (-80.2626, 1, (1.69895, 30)),
        (10.8474, 4.2438, None),
        (42.4175, 1.9813, (1.58913, 61.3)),
        (-31.1207, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US8576493B2/embodiment-2")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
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
            is_stop=i == 7,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    if angle:
        lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for p, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, HALF_FIELD_1 if p == 1 else 0.0)
    out[f"f_{p}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{p}"] = -value(y[-2]) / value(u[-2])
    if p == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
