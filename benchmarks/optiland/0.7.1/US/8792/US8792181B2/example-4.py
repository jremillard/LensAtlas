"""US8792181B2/example-4: zoom lens, 12 elements, 4.61 to 87.75 mm, f/3.61 to 7. Optiland 0.7.1.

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
    1: (4.61, 3.61, 35.84, 0.69, 16.42, 1.74, 3.21, 5.82),
    2: (21.13, 5.03, 10.39, 12.67, 4.35, 6.58, 6.25, 11.37),
    3: (87.75, 7.0, 2.53, 21.97, 0.45, 9.68, 17.74, 3.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    12: (-0.366538, -3.98545e-06, 6.99669e-05, -8.71255e-06, 5.68608e-07),
    13: (0.0, 5.34427e-04, 8.74582e-05, -1.24782e-05, 8.26184e-07),
    17: (0.0, 7.93569e-04, 4.38395e-05, -1.11448e-05, 6.07158e-07),
    18: (-8.36986, -7.24864e-04, 4.26216e-05, -3.08174e-06, -1.50666e-07),
}  # fmt: skip


def rows(d5, d11, d18, d20, d23):
    """Surfaces 1 to 25: radius, thickness, (index, Abbe number)."""
    return [
        (36.151, 0.8, (1.84666, 23.9)),  # 1
        (22.52, 3.2, (1.497, 81.5)),
        (515.629, 0.1, None),
        (26.169, 2.0, (1.713, 53.9)),
        (132.397, d5, None),  # 5
        (391.184, 0.4, (1.883, 40.8)),
        (5.455, 3.0, None),
        (-18.834, 0.4, (1.804, 46.6)),
        (24.814, 0.1, None),
        (11.418, 1.29, (1.95906, 17.5)),  # 10
        (51.209, d11, None),
        (8.39, 1.3, (1.62263, 58.2)),
        (-32.244, 1.1, None),
        (INF, 1.3, None),  # 14: stop
        (15.471, 0.5, (1.84666, 23.9)),  # 15
        (6.858, 0.46, None),
        (49.184, 1.4, (1.55332, 71.7)),
        (-10.061, d18, None),
        (-228.017, 0.4, (1.883, 40.8)),
        (30.607, d20, None),  # 20
        (15.069, 2.5, (1.7725, 49.6)),
        (-49.627, 0.5, (1.92286, 18.9)),
        (-294.25, d23, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.33, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8792181B2/example-4")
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
