"""US11061203B2/example-1: zoom lens, 12 elements, 12.16 to 47.44 mm, f/1.75 to 4.09. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.16, 1.75, 41.48, 46.87, 2.71, 3.68, 7.46),
    2: (23.45, 2.92, 24.63, 24.97, 11.27, 21.85, 2.63),
    3: (47.44, 4.09, 12.77, 3.07, 38.58, 15.61, 3.45),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -6.78351e-06, -2.57399e-09, 6.82474e-11, -4.18054e-13, 1.16584e-15),
    9: (0.0, 4.46895e-06, -5.85355e-09, 8.33723e-11, -3.80119e-13, 9.88314e-16),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (206.34, 2.0, (1.83481, 42.7)),  # 1
        (20.274, 12.65, None),
        (-36.422, 1.5, (1.48749, 70.2)),
        (INF, 0.7, None),
        (60.762, 2.5, (1.89286, 20.4)),  # 5
        (302.776, d6, None),
        (INF, 0.81, None),  # 7: stop
        (44.891, 6.6, (1.58313, 59.4)),
        (-47.024, 0.81, None),
        (17.758, 6.0, (1.497, 81.5)),  # 10
        (771.057, 1.0, (1.51742, 52.4)),
        (15.71, 3.45, None),
        (74.624, 0.9, (1.90366, 31.3)),
        (22.377, 5.3, (1.497, 81.5)),
        (-29.313, d15, None),  # 15
        (-53.205, 0.8, (1.497, 81.5)),
        (42.356, d17, None),
        (23.122, 6.8, (1.83481, 42.7)),
        (122.738, 1.2, (1.68893, 31.1)),
        (16.917, 1.79, None),  # 20
        (23.562, 6.3, (1.497, 81.5)),
        (-57.412, d22, None),
        (INF, 1.2, (1.51633, 64.1)),
        (INF, 5.35, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11061203B2/example-1")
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
