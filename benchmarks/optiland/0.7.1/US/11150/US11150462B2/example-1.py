"""US11150462B2/example-1: endoscope objective at two focus positions. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import AbbeMaterialE
from optiland.optic import Optic

INF = np.inf
E = 0.546074

POSITIONS = {  # focal length, F-number, half field, object distance, d10, d12, d17
    1: (1.044, 2.99, 68.4, 26.5, 0.28, 1.131, -0.000253),
    2: (1.063, 3.07, 64.0, 8.95, 0.855, 0.556, -0.000236),
}


def rows(d10, d12, d17):
    """(radius, thickness, (index, Abbe number) at the e line or None) for surfaces 1 to 17."""
    return [
        (INF, 0.38, (1.88815, 40.76)),
        (1.415, 0.869, None),
        (INF, 0.62, (1.523, 65.13)),
        (INF, 0.38, None),
        (-3.397, 0.484, (1.51825, 64.14)),
        (INF, 2.893, (1.88815, 40.76)),
        (-4.011, 0.05, None),
        (3.732, 0.795, (1.48915, 70.23)),
        (INF, 0.25, None),
        (INF, d10, None),
        (3.31, 0.468, (1.80642, 34.97)),
        (2.418, d12, None),
        (4.145, 1.622, (1.77621, 49.6)),
        (-1.677, 0.5, (1.93429, 18.9)),
        (-4.343, 0.842, None),
        (INF, 2.0, (1.51825, 64.14)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance):
    lens = Optic("US11150462B2/example-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterialE(*glass) if glass else "air",
            is_stop=i == 10,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(E, is_primary=True)
    return lens


out = {}
for number, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle, distance)
    out[f"f_{number}"] = value(lens.paraxial.f2())
    if number == 1:
        # The chief ray leaves the object at the half field angle. Optiland places the point of a
        # near object with the paraxial entrance pupil, and the real chief ray from there has
        # another angle. So the ray is traced with the object at infinity: at this angle only one
        # ray meets the center of the stop.
        lens = build(rows(*spaces), focal / f_number, angle, INF)
        lens.ray_tracer.set_aiming("robust")
        out["ih_1"] = abs(value(lens.trace_generic(0, 1, 0, 0, E).y))
print(json.dumps(out))
