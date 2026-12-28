"""US10133042B2/data-4: zoom lens, 16 elements, 4.25 to 106.25 mm, f/1.6 to 2.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d23
    1: (4.25, 1.6, 32.71, 0.6, 33.23, 7.88, 0.6),
    2: (31.96, 2.1, 5.36, 29.83, 10.04, 2.81, 5.67),
    3: (106.25, 2.5, 1.62, 38.42, 4.95, 6.05, 2.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.685314, 4.886e-07, 1.75062e-08, 6.87319e-10, -6.78625e-12),
    18: (-25.638, 4.34115e-05, -1.6223e-07, 0.0, 0.0),
    21: (-0.999808, 6.77253e-06, -3.01779e-08, 1.6636e-09, 0.0),
    28: (-1.57848, -5.19192e-05, 4.40893e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (84.334, 1.25, (1.84666, 23.9)),  # 1
        (46.682, 5.31, (1.59522, 67.7)),
        (389.475, 0.1, None),
        (53.343, 4.25, (1.59522, 67.7)),
        (375.565, 0.1, None),  # 5
        (40.115, 2.81, (1.59522, 67.7)),
        (68.85, d7, None),
        (72.907, 0.45, (2.001, 29.1)),
        (7.84, 2.38, None),
        (-21.115, 1.84, (1.92286, 18.9)),  # 10
        (-6.506, 0.4, (2.001, 29.1)),
        (33.665, 0.99, None),
        (21.718, 1.98, (1.92286, 18.9)),
        (-36.528, 0.4, (2.001, 29.1)),
        (-1102.823, d15, None),  # 15
        (INF, 1.0, None),  # 16: stop
        (11.172, 5.2, (1.76802, 49.2)),
        (-107.146, 0.15, None),
        (17.772, 0.55, (1.95375, 32.3)),
        (8.91, d20, None),  # 20
        (13.136, 4.06, (1.6935, 53.2)),
        (-14.003, 0.5, (2.10205, 16.8)),
        (-24.078, d23, None),
        (33.041, 0.5, (1.7725, 49.6)),
        (8.446, 11.28, None),  # 25
        (12.478, 0.5, (2.10205, 16.8)),
        (11.788, 1.92, (1.6935, 53.2)),
        (-64.457, 4.3, None),
        (INF, 1.44, (1.51633, 64.1)),
        (INF, 0.5, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10133042B2/data-4")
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
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
