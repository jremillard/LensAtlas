"""US12189098B2/example-5: nine-element telephoto zoom at three positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5876

POSITIONS = [  # f, F-number, half field, d4, d6, d8, d15, d17
    (68.17, 4.12, 8.9, 1.38, 7.04, 43.09, 20.26, 7.23),
    (126.83, 4.12, 4.79, 36.37, 13.55, 1.59, 8.08, 19.41),
    (156.8, 4.12, 3.89, 48.03, 2.32, 1.15, 2.42, 25.06),
]


def rows(d4, d6, d8, d15, d17):
    """(radius, thickness, (index, Abbe number) or None) for surfaces 1 to 21."""
    return [
        (46.858, 7.63, (1.497, 81.5)),
        (-79.53, 2.83, None),
        (-71.562, 1.3, (1.883, 40.8)),
        (-274.316, d4, None),
        (-77.084, 0.8, (1.57099, 50.8)),
        (53.024, d6, None),
        (107.81, 0.81, (1.95906, 17.5)),
        (193.512, d8, None),
        (24.269, 3.53, (1.48749, 70.2)),
        (-141.966, 8.43, None),
        (INF, 8.12, None),
        (39.009, 1.71, (1.53775, 74.7)),
        (-57.992, 0.46, None),
        (-26.465, 0.6, (1.963, 24.1)),
        (-98.143, d15, None),
        (-34.48, 0.59, (1.497, 81.5)),
        (21.934, d17, None),
        (-706.48, 2.28, (1.92286, 18.9)),
        (-40.776, 6.78, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12189098B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 11,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for n, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{n}"] = value(lens.paraxial.f2())
    # Cut after surface 19, the last with power: back focus with the plate as air.
    y, u = build(rows(*spaces)[:19], focal / f_number, angle).paraxial.marginal_ray()
    out[f"bf_{n}"] = -value(y[-2]) / value(u[-2])
    if n == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, D).y))
print(json.dumps(out))
