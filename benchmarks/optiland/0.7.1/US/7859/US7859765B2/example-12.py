"""US7859765B2/example-12: zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.46 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.46, 3.46, 33.49, 0.4, 14.62, 3.7, 9.01),
    2: (10.9, 4.47, None, 3.54, 6.77, 5.34, 12.08),
    3: (18.61, 6.0, None, 1.81, 1.8, 12.85, 11.27),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.51545e-04, -1.39542e-05, -1.03098e-06, 0.0),
    6: (20.18, -3.60247e-05, 8.08672e-06, -2.36692e-06, 1.12404e-07),
    9: (0.0, 4.00371e-06, 4.88468e-07, -7.59255e-08, 5.60939e-09),
    11: (0.0, -6.71385e-05, 5.65756e-06, -5.44207e-08, 0.0),
    14: (0.0, 1.24426e-03, 2.67466e-05, 5e-06, 0.0),
    15: (0.0, -1.29666e-04, 3.85564e-05, -4.52432e-06, 1.98277e-07),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.883, 40.76)),  # 1
        (9.032, 1.22, None),
        (INF, 6.1, (1.883, 40.76)),
        (INF, 0.2, None),
        (41.629, 1.5, (1.80139, 45.45)),  # 5
        (-19.789, d6, None),
        (-14.224, 0.8, (1.883, 40.76)),
        (11.048, 1.54, (1.82114, 24.06)),
        (-98.307, d9, None),
        (INF, -0.5, None),  # 10: stop
        (5.593, 2.3, (1.58313, 59.38)),
        (6.682, 0.6, (1.84666, 23.78)),
        (4.377, 2.5, (1.59201, 67.02)),
        (-301.863, d14, None),
        (-36.896, 1.0, (1.52542, 55.78)),  # 15
        (-3936.644, d16, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.27, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.23, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-12")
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
