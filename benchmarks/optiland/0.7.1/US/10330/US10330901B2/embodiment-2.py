"""US10330901B2/embodiment-2: zoom lens, 12 elements, 5.92 to 43.77 mm, f/1.64 to 5.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d18, d23
    1: (5.92, 1.64, 59.6, 47.98, 2.7, 1.93, 9.88),
    2: (13.9, 2.95, 22.2, 30.32, 12.61, 15.31, 4.25),
    3: (43.77, 5.35, 6.93, 3.84, 39.26, 15.78, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-0.836737, 1.15443e-05, 4.49518e-08, -5.69e-11, 1.2229e-12),
    9: (0.0, 4.15633e-05, -6.09594e-08, -5.77203e-12, 0.0),
    15: (0.0, -1.51065e-04, 1.86197e-06, -3.61048e-08, 0.0),
    16: (0.148515, -1.11873e-04, 1.81963e-06, -2.50833e-08, 0.0),
}  # fmt: skip


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (83.053, 1.2, (1.7725, 49.6)),  # 1
        (16.31, 11.43, None),
        (-46.834, 1.0, (1.59522, 67.7)),
        (133.274, 0.12, None),
        (32.043, 1.89, (1.99692, 16.4)),  # 5
        (48.251, d6, None),
        (INF, 1.0, None),  # 7: stop
        (15.785, 3.45, (1.8061, 40.7)),
        (-84.917, 0.36, None),
        (18.372, 1.83, (1.497, 81.5)),  # 10
        (88.817, 0.5, (1.85478, 24.8)),
        (12.308, 2.72, None),
        (-41.652, 1.65, (1.43875, 94.9)),
        (-16.447, d14, None),
        (-28.81, 0.5, (1.58313, 59.4)),  # 15
        (24.957, 2.32, None),
        (-8.515, 2.01, (1.883, 40.8)),
        (-9.0, d18, None),
        (21.2, 3.52, (1.59522, 67.7)),
        (-119.656, 0.42, None),  # 20
        (20.121, 3.38, (1.7725, 49.6)),
        (-97.773, 0.55, (1.95906, 17.5)),
        (66.677, d23, None),
        (INF, 1.75, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10330901B2/embodiment-2")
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
