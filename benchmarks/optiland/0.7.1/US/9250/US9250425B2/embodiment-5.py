"""US9250425B2/embodiment-5: camera zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d17
    1: (18.55, 3.54, 39.0, 32.393, 4.492, 2.414, 1.837),
    2: (31.497, 4.55, 39.0, 16.516, 3.046, 1.5, 20.075),
    3: (53.4, 5.72, 39.0, 1.2, 3.427, 3.606, 32.903),
}

ASPHERES = {  # K, A4, A6, A8
    3: (0, 5.92e-05, -1.71e-07, 3.83e-10),
    4: (0, 5.31e-05, -1.29e-07, 3.55e-11),
    7: (0, -3.23e-05, 2.98e-08, 2.34e-10),
    8: (0, -4.14e-06, 2.42e-07, -8.37e-10),
    12: (0, -6.4e-05, 1.83e-07, -1.55e-09),
}


def rows(d6, d11, d14, d17):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 22."""
    return [
        (42.748, 1.2, (1.72916, 54.67)),
        (16.379, 9.667, None),
        (410.696, 1.2, (1.58313, 59.39)),
        (22.268, 3.91, None),
        (24.505, 3.634, (1.8061, 33.23)),
        (54.109, d6, None),
        (17.762, 3.634, (1.6935, 53.19)),
        (-70.577, 0.15, None),
        (34.349, 0.8, (1.68893, 31.08)),
        (18.713, 2.3, None),
        (INF, d11, None),
        (112.977, 1.0, (1.68893, 31.08)),
        (15.224, 5.0, (1.497, 81.61)),
        (-15.224, d14, None),
        (-92.748, 1.845, (1.84666, 23.78)),
        (-17.079, 1.0, (1.80611, 40.73)),
        (28.658, d17, None),
        (599.698, 2.323, (1.72916, 54.68)),
        (-51.416, 1.0, (1.8, 29.84)),
        (-207.675, 18.0, None),
        (INF, 2.0, (1.5168, 64.2)),
        (INF, 3.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0):
    lens = Optic("US9250425B2/embodiment-5")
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
            is_stop=i == 11,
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
for number, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle if number == 1 else 0.0)
    out[f"f_{number}"] = value(lens.paraxial.f2())
    if number == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
