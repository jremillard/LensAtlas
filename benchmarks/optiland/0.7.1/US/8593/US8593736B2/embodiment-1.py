"""US8593736B2/embodiment-1: zoom lens, 25 elements, 8.2 to 738 mm, f/1.8 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 27

POSITIONS = {  # focal length, F-number, half field, d12, d19, d26
    1: (8.2, 1.8, 33.85, 2.65, 242.4, 3.0),
    2: (320.0, 1.8, 0.98, 147.67, 39.3, 61.08),
    3: (738.0, 4.0, 0.43, 154.81, 3.51, 89.72),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (55.0859, 1.39713e-06, -4.03371e-10, -1.43726e-13),
    21: (8.31666, 1.33817e-07, 2.68279e-11, 3.43705e-15),
    26: (-66418.3, 6.33192e-07, -2.04475e-12, -2.60891e-14),
}  # fmt: skip


def rows(d12, d19, d26):
    """Surfaces 1 to 48: radius, thickness, (index, Abbe number)."""
    return [
        (-596.824, 6.0, (1.834, 37.2)),  # 1
        (650.444, 10.68, None),
        (6177.556, 15.81, (1.43387, 95.1)),
        (-470.417, 0.25, None),
        (987.962, 21.13, (1.43387, 95.1)),  # 5
        (-435.802, 16.57, None),
        (316.944, 25.33, (1.43387, 95.1)),
        (-784.095, 0.25, None),
        (233.492, 16.59, (1.43387, 95.1)),
        (709.224, 1.2, None),  # 10
        (142.823, 17.17, (1.43875, 94.9)),
        (260.349, d12, None),
        (453.585, 2.2, (2.0033, 28.3)),
        (32.015, 12.67, None),
        (-32.503, 1.4, (1.755, 52.3)),  # 15
        (148.424, 8.44, (1.95906, 17.5)),
        (-56.574, 0.29, None),
        (-60.68, 1.6, (1.90366, 31.3)),
        (-119.627, d19, None),
        (119.283, 12.13, (1.59522, 67.7)),  # 20
        (-402.94, 0.2, None),
        (97.17, 13.59, (1.59522, 67.7)),
        (-351.177, 0.2, None),
        (75.365, 2.3, (1.80518, 25.4)),
        (41.438, 20.22, (1.43875, 94.9)),  # 25
        (-6022.05, d26, None),
        (INF, 2.13, None),  # 27: stop
        (-112.914, 1.4, (1.883, 40.8)),
        (27.001, 6.75, (1.80518, 25.4)),
        (-76.507, 3.0, None),  # 30
        (-34.763, 3.5, (1.883, 40.8)),
        (160.449, 8.86, None),
        (-75.716, 2.5, (1.834, 37.2)),
        (-107.967, 5.72, (1.51823, 58.9)),
        (-28.865, 14.35, None),  # 35
        (-76.195, 3.66, (1.51742, 52.4)),
        (-38.903, 3.12, None),
        (-262.036, 2.5, (1.883, 40.8)),
        (40.083, 6.06, (1.53172, 48.8)),
        (-63.891, 0.2, None),  # 40
        (436.447, 5.57, (1.497, 81.5)),
        (-29.789, 2.5, (1.883, 40.8)),
        (-101.267, 1.18, None),
        (54.276, 5.93, (1.48749, 70.2)),
        (-58.327, 10.0, None),  # 45
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.51633, 64.2)),
        (INF, 9.85, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8593736B2/embodiment-1")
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
            is_stop=i == STOP,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
