"""US8284497B2/example-1: zoom lens, 9 elements, 5.12 to 34.13 mm, f/3.81 to 5.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d18, d22
    1: (5.12, 3.81, 39.75, 0.4963, 10.6111, 1.8929, 3.4417, 0.418308),
    2: (13.22, 5.36, None, 6.6542, 5.138, 6.9171, 3.8337, 0.38265),
    3: (34.13, 5.85, None, 14.5132, 1.4175, 8.8717, 3.2657, 0.396064),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.8357e-06, -4.8326e-09, 0.0, 0.0),
    6: (0.0, -2.9073e-03, 2.7758e-04, -1.0875e-05, 1.68e-07),
    7: (0.3365, -3.2517e-03, 3.3121e-04, -1.3966e-05, 2.3361e-07),
    11: (0.6252, -2.533e-03, -1.016e-04, 0.0, 0.0),
    12: (2.8965, 1.0779e-03, 1.3097e-06, 0.0, 0.0),
    17: (0.0, 3.0469e-04, 1.1162e-05, -6.966e-07, 1.7683e-08),
}  # fmt: skip


def rows(d3, d9, d16, d18, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (21.0505, 0.8, (1.94595, 17.98)),  # 1
        (13.9501, 3.9, (1.85135, 40.1)),
        (147.9135, d3, None),
        (40.3153, 0.8, (1.883, 40.77)),
        (5.741, 2.4, None),  # 5
        (-700.0, 0.7, (1.85135, 40.04)),
        (7.2742, 0.55, None),
        (8.7056, 1.4, (1.94595, 17.98)),
        (36.0222, d9, None),
        (INF, -0.25, None),  # 10: stop
        (4.9392, 2.0, (1.49561, 82.19)),
        (-7.7613, 0.45, None),
        (5.6401, 1.4, (1.7725, 49.61)),
        (-1991.1, 0.45, (1.90366, 31.27)),
        (3.2485, 0.6, None),  # 15
        (INF, d16, None),
        (19.7012, 2.5, (1.53113, 55.73)),
        (-17.6818, d18, None),
        (INF, 0.21, (1.5168, 64.12)),
        (INF, 0.39, None),  # 20
        (INF, 0.5, (1.5168, 64.12)),
        (INF, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8284497B2/example-1")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
