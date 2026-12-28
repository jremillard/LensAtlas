"""US9715092B2/embodiment-3: zoom lens, 10 elements, 1.88 to 7.5 mm, f/1.6 to 3.5. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18
    1: (1.88, 1.6, 81.05, 19.35, 1.5, 1.53),
    2: (3.09, 1.99, 80.99, 9.68, 3.51, 2.55),
    3: (7.5, 3.5, 30.71, 1.5, 7.12, 10.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.60393, -6.92722e-05, -1.14491e-06, 6.40109e-08, -1.62662e-09),
    11: (0.0, 2.14069e-04, -1.41998e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (22.154, 1.0, (1.7725, 49.6)),  # 1
        (11.089, 3.12, None),
        (25.416, 0.7, (1.7725, 49.6)),
        (6.505, 8.22, None),
        (-15.443, 0.4, (1.72916, 54.7)),  # 5
        (17.588, 0.15, None),
        (15.031, 1.41, (1.95906, 17.5)),
        (74.562, d8, None),
        (INF, 1.0, None),  # 9: stop
        (11.626, 5.81, (1.6935, 53.2)),  # 10
        (-34.115, 1.57, None),
        (49.436, 0.4, (1.84666, 23.8)),
        (9.584, 2.49, (1.497, 81.5)),
        (-13.77, 0.15, None),
        (-269.774, 1.08, (1.497, 81.5)),  # 15
        (-17.814, d16, None),
        (-48.004, 0.7, (1.7725, 49.6)),
        (53.579, d18, None),
        (16.426, 1.95, (1.497, 81.5)),
        (-29.481, 2.0, None),  # 20
        (INF, 2.0, (1.51633, 64.1)),
        (INF, 1.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9715092B2/embodiment-3")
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
