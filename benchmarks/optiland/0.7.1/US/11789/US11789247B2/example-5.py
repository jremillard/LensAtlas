"""US11789247B2/example-5: zoom lens, 10 elements, 6 to 17.7 mm, f/2.88 to 4.63. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d20
    1: (6.0, 2.88, 47.2, 12.98, 1.75, 3.26, 5.71),
    2: (9.61, 3.55, 37.94, 5.99, 4.45, 6.55, 4.87),
    3: (17.7, 4.63, 24.03, 0.98, 8.57, 14.33, 2.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, -3.34711e-04, -5.08396e-06, -3.51487e-08, -9.41045e-09, 3.50391e-10, -6.25488e-12),
    10: (0.0, -1.34397e-04, -4.85187e-07, 7.58034e-09, -8.54485e-10, 0.0, 0.0),
    11: (0.0, 1.903e-04, -9.921e-07, 1.91128e-08, -7.82406e-10, 0.0, 0.0),
    18: (0.0, 1.53172e-04, -2.23324e-06, 5.13847e-08, -1.10708e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (19.713, 0.8, (1.883, 40.8)),  # 1
        (7.51, 2.52, None),
        (13.871, 0.7, (1.55332, 71.7)),
        (6.667, 4.12, None),
        (-14.591, 0.5, (1.497, 81.5)),  # 5
        (82.003, 0.1, None),
        (21.488, 1.7, (1.85478, 24.8)),
        (-205.657, d8, None),
        (INF, 0.5, None),  # 9: stop
        (8.533, 2.67, (1.62263, 58.2)),  # 10
        (-22.928, 2.8, None),
        (-34.596, 0.4, (1.91082, 35.3)),
        (6.606, 2.88, (1.497, 81.5)),
        (-19.126, 0.15, None),
        (25.493, 1.78, (1.497, 81.5)),  # 15
        (-13.3, d16, None),
        (159.963, 0.5, (1.59201, 67)),
        (13.238, d18, None),
        (112.954, 2.39, (1.72916, 54.7)),
        (-26.473, d20, None),  # 20
        (INF, 0.59, (1.51633, 64.1)),
        (INF, 0.71, None),
        (INF, 0.5, (1.51633, 64.1)),
        (INF, 1.2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11789247B2/example-5")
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
