"""US11751754B2/example-4: 11-element endoscope zoom at two positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
D = 0.5875618

POSITIONS = {  # focal length, F-number, object distance, d8, d12
    1: (0.98, 4.433, 17.3, 1.57194, 0.2103),
    2: (1.17, 5.034, 1.75, 0.2573, 1.52494),
}


def rows(d8, d12):
    """Radius, thickness, (index, Abbe number); surfaces 1 to 21."""
    return [
        (INF, 0.31, (1.883, 40.76)),
        (1.185, 1.4966, None),
        (-2.5987, 0.2782, (1.883, 40.76)),
        (1.8543, 0.8726, (1.80518, 25.42)),
        (-3.1589, 0.4373, None),
        (-4.4343, 0.5238, (1.51633, 64.14)),
        (-2.0077, 0.2805, (1.883, 40.76)),
        (-2.1264, d8, None),
        (INF, 0, None),  # stop
        (2.2209, 0.4113, (1.48749, 70.23)),
        (-2.6888, 0.2805, (1.74077, 27.79)),
        (-16.1353, d12, None),
        (-9.7228, 0.2805, (1.48749, 70.23)),
        (1.9879, 0.1414, None),
        (2.9777, 0.7659, (1.51742, 52.43)),
        (-1.6381, 0.2805, (1.95906, 17.47)),
        (-2.4236, 0.0542, None),
        (INF, 0.2828, (1.744, 44.78)),
        (-8.2626, 0.6812, None),
        (INF, 5.2147, (1.63854, 55.38)),
        (INF, 0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US11751754B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == 9,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(D, is_primary=True)
    return lens


out = {}
for position, (focal, f_number, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
