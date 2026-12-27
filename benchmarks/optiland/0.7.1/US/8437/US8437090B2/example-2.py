"""US8437090B2/example-2: zoom lens, 12 elements, 5.13 to 68.26 mm, f/3.55 to 6.09. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d20, d23
    1: (5.13, 3.55, 37.53, 0.97, 16.79, 1.9, 5.93, 4.28),
    2: (14.29, 4.56, None, 8.78, 5.54, 2.05, 6.98, 11.92),
    3: (68.26, 6.09, None, 24.55, 0.52, 4.62, 16.94, 7.24),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-1.09648, 7.01327e-04, 1.67084e-05, -4.05009e-07, 2.3046e-08),
    12: (-1.13386, 5.16885e-05, -3.63367e-06, 3.63312e-06, -1.6754e-07),
    13: (-142.198, -3.07739e-05, 8.68663e-06, 2.96062e-06, -1.33285e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (46.105, 0.9, (1.84666, 23.9)),  # 1
        (28.149, 2.5, (1.497, 81.5)),
        (-896.593, 0.2, None),
        (29.174, 1.95, (1.6968, 55.5)),
        (133.477, d5, None),  # 5
        (-107.677, 1.03, (1.85135, 40.1)),
        (5.781, 2.23, None),
        (-25.388, 0.6, (1.804, 46.6)),
        (19.958, 0.2, None),
        (10.787, 1.4, (1.94595, 18)),  # 10
        (48.53, d11, None),
        (8.02, 1.4, (1.58313, 59.4)),
        (-43.077, 0.92, None),
        (INF, 1.48, None),  # 14: stop
        (14.032, 0.6, (1.94595, 18)),  # 15
        (7.726, 0.37, None),
        (28.459, 1.45, (1.60311, 60.6)),
        (-11.506, d18, None),
        (-21.561, 0.5, (1.48749, 70.2)),
        (34.086, d20, None),  # 20
        (16.262, 2.0, (1.6968, 55.5)),
        (-35.941, 0.6, (1.72825, 28.5)),
        (-616.53, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 0.4, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8437090B2/example-2")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
