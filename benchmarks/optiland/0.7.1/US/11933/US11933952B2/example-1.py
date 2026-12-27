"""US11933952B2/example-1: 23-element zoom lens at four positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [  # f, half field, d16, d18, d25, d31
    (19.77, 50.9, 20.95, 25.72, 1.49, 16.54),
    (23.5, 44.7, 13.23, 25.05, 11.9, 14.52),
    (27.92, 39.1, 8.49, 21.66, 22.65, 11.9),
    (46.86, 25.7, 5.89, 0.81, 56.66, 1.34),
]

ASPHERES = {  # K, A4, A6, A8, A10
    1: (0, 2.4074094e-06, -8.8381571e-10, 1.513061e-13, 4.9398185e-18),
    3: (0, -2.9095355e-07, -6.6801666e-10, 2.2215613e-12, -8.4723249e-16),
    17: (0, 4.333147e-07, 5.381604e-12, 1.9714745e-13, -4.6997546e-17),
    43: (0, 3.5158499e-06, -9.7576026e-10, 1.6607549e-12, -2.9832219e-15),
}


def rows(d16, d18, d25, d31):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 43."""
    return [
        (197.6901, 2.13, (1.8061, 33.27)),
        (36.0268, 12.83, None),
        (83.8474, 2.9, (1.72916, 54.68)),
        (50.12, 14.41, None),
        (-99.1263, 2.32, (1.7725, 49.6)),
        (-295.3804, 0.14, None),
        (-384.7905, 4.51, (1.84666, 23.78)),
        (-96.751, 6.08, None),
        (-47.2592, 2.03, (1.437, 95.1)),
        (-164.1124, 0.93, None),
        (311.5971, 8.69, (1.60863, 46.6)),
        (-81.7048, 1.17, None),
        (178.1816, 2.5, (1.89286, 20.36)),
        (91.8627, 6.1, None),
        (91.9406, 1.5, (1.6727, 32.18)),
        (61.1884, d16, None),
        (311.9817, 3.0, (1.883, 40.76)),
        (-535.3894, d18, None),
        (121.672, 8.86, (1.63246, 63.77)),
        (-63.0221, 1.97, (1.8515, 40.78)),
        (-268.1054, 2.2, None),
        (75.3389, 3.14, (1.497, 81.61)),
        (206.2248, 5.23, None),
        (206.6968, 3.99, (1.497, 81.61)),
        (-143.7754, d25, None),
        (INF, 6.12, None),
        (124.8302, 5.45, (1.84666, 23.78)),
        (-35.8318, 1.24, (1.883, 40.76)),
        (133.5968, 5.08, None),
        (-42.2691, 1.0, (1.90043, 37.37)),
        (-833.9226, d31, None),
        (150.6508, 1.0, (1.85545, 36.6)),
        (44.6925, 7.82, (1.55215, 71.99)),
        (-62.2986, 0.12, None),
        (62.8452, 9.07, (1.497, 81.61)),
        (-55.5875, 4.89, None),
        (103.2891, 2.82, (1.5176, 63.54)),
        (375.3143, 1.8, None),
        (52.2294, 3.56, (1.437, 95.1)),
        (156.1328, 3.88, None),
        (-80.6794, 2.32, (1.85, 27.03)),
        (53.2779, 5.43, (1.437, 95.1)),
        (-148.112, 37.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11933952B2/example-1")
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
            is_stop=i == 26,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / 2.76, angle)
    out[f"f_{n}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{n}"] = -value(y[-2]) / value(u[-2])
    if n == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
