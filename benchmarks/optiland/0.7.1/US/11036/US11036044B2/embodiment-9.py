"""US11036044B2/embodiment-9: fourteen-element lens at three focus positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, half field, d21, d24, d26
    1: (32.49, 1.38, 33.66, 7.71, 4.52, 10.02),
    2: (32.31, 1.37, 33.81, 5.41, 6.82, 9.9),
    3: (32.67, 1.38, 33.52, 9.96, 2.27, 10.11),
}

ASPHERE_15 = (4.82454, 1.27386e-05, 2.4658e-09, -1.63965e-11, 1.16481e-14)  # K, A4 to A10


def rows(d21, d24, d26):
    """radius, thickness, (index, Abbe number) or None for surfaces 1 to 26."""
    return [
        (320.116, 2.8, (1.51633, 64.1)),
        (41.977, 5.78, None),
        (174.176, 2.3, (1.51823, 58.9)),
        (39.095, 14.53, None),
        (83.274, 4.44, (1.7725, 49.6)),
        (-395.333, 6.26, None),
        (57.067, 5.14, (1.7725, 49.6)),
        (-200.681, 8.71, None),
        (607.365, 6.47, (1.7725, 49.6)),
        (-28.883, 1.5, (1.65412, 39.7)),
        (57.419, 4.23, None),
        (INF, 7.82, None),
        (-19.812, 1.6, (1.80518, 25.4)),
        (162.417, 4.9, (1.83481, 42.7)),
        (-75.797, 0.2, None),
        (-470.465, 6.6, (1.7725, 49.6)),
        (-32.806, 0.2, None),
        (-154.187, 6.32, (1.7725, 49.6)),
        (-34.95, 3.3, None),
        (47.718, 3.77, (1.84666, 23.8)),
        (50.234, d21, None),
        (213.116, 1.5, (1.755, 52.3)),
        (42.705, 9.86, (1.497, 81.5)),
        (-106.144, d24, None),
        (-93.006, 1.5, (1.6516, 58.5)),
        (-311.395, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11036044B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i == 15:
            conic, *terms = ASPHERE_15
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],
            }  # starts with r^2
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            is_stop=i == 12,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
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
for name, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    y, u = lens.paraxial.marginal_ray()
    out[f"bf_{name}"] = -value(y[-2]) / value(u[-2])
    lens.ray_tracer.set_aiming("robust")
    out[f"ih_{name}"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
