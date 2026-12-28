"""US7656590B2/example-1: zoom lens, 7 elements, 7.71 to 22.1 mm, f/2.88 to 5.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (7.71, 2.88, 31.755, 15.26, 1.0, 2.76, 3.76),
    2: (10.35, 3.4, 23.96, 10.54, 5.1, 1.65, 3.13),
    3: (13.4, 3.98, 18.72, 7.33, 7.34, 2.46, 2.66),
    4: (18.19, 4.79, 14.02, 3.74, 10.76, 2.82, 2.49),
    5: (22.1, 5.49, 11.695, 2.18, 12.11, 4.55, 2.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.696, 8.15954e-04, -9.02964e-06, 7.06618e-08, 1.64985e-10),
    2: (-7.816, 5.9379e-04, -1.17684e-05, 0.0, 0.0),
    3: (-418.955, 5.24806e-04, -3.91612e-06, -1.24273e-07, 2.82606e-09),
    5: (0.139, -6.03643e-04, -5.3123e-05, 2.70195e-06, 0.0),
    6: (0.0, 6.99714e-04, -7.25503e-05, 8.68547e-06, -1.54245e-07),
    11: (0.0, -1.32093e-05, -4.00985e-06, 1.5693e-07, -5.79143e-09),
    13: (-0.432, 3.83764e-04, -7.83432e-06, 1.38963e-07, -4.62646e-10),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (-11.981, 0.7, (1.58313, 59.38)),  # 1
        (37.532, 0.7, (1.63494, 23.22)),
        (-210.729, d3, None),
        (INF, 0.0, None),  # 4: stop
        (4.871, 1.5, (1.83481, 42.71)),  # 5
        (-86.685, 0.15, None),
        (13.016, 1.08, (1.883, 40.76)),
        (457.725, 0.51, (1.80518, 25.42)),
        (3.309, d9, None),
        (50.796, 0.8, (1.52542, 55.78)),  # 10
        (23.127, d11, None),
        (30.869, 2.6, (1.58313, 59.38)),
        (-9.13, d13, None),
        (INF, 0.5, (1.54771, 62.84)),
        (INF, 0.5, None),  # 15
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7656590B2/example-1")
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
