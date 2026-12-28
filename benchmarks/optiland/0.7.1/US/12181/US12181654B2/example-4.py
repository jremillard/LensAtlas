"""US12181654B2/example-4: five-element endoscope lens at two object distances. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
E = 0.546074

POSITIONS = {  # focal length, F-number, half field, object distance, d4, d6
    1: (0.557, 3.53, 63.55, 12.0, 0.842, 0.4636),
    2: (0.543, 3.52, 65.65, 4.67, 0.952, 0.3535),
}


def rows(d4, d6):
    """radius, thickness, (ne, Ve) or None for surfaces 1 to 14."""
    return [
        (INF, 0.17, (1.88815, 40.78)),
        (0.6692, 0.4, None),
        (INF, 0.33, (1.49557, 75)),
        (INF, d4, None),
        (-0.9478, 0.4, (1.51825, 64.14)),
        (-0.9478, d6, None),
        (INF, 0.02, None),
        (1.6435, 0.88, (1.58482, 40.75)),
        (-31.7941, 0.285, None),
        (1.2698, 0.935, (1.48915, 70.23)),
        (-0.8328, 0.223, (1.93429, 18.9)),
        (-2.1041, 0.61, None),
        (INF, 0.65, (1.51825, 64.14)),
        (INF, 0.38, (1.507, 63.26)),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance):
    lens = Optic("US12181654B2/example-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            is_stop=i == 7,
            material=AbbeMaterialE(*glass) if glass else "air",
        )
    lens.surfaces.add(index=len(table) + 1)  # the image lies on the back of the last plate
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(E, is_primary=True)
    return lens


out = {}
for name, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle, distance)
    out[f"f_{name}"] = value(lens.paraxial.f2())
    if name == 1:
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, E).y))
print(json.dumps(out))
