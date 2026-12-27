"""US8049969B2/example-1: zoom lens, 9 elements, 4.53 to 30.44 mm, f/2.9 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d14, d16, d18
    1: (4.53, 2.9, 44.765, 26.79, 1.45, 2.1, 1.73),
    2: (14.89, 4.92, None, 5.67, 5.28, 7.57, 4.48),
    3: (30.44, 6.0, None, 1.75, 12.48, 14.34, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.87289e-04, -5.00851e-06, 2e-08, 0.0),
    2: (0.0, -5.4518e-06, 1.16965e-05, -8.44512e-08, -1.88012e-09),
    3: (0.0, -5.9247e-04, 4.38677e-06, 1.33432e-10, 0.0),
    4: (0.0, -5.24331e-04, 5.02508e-06, 0.0, 0.0),
    6: (0.0, -4.1735e-04, -5.33984e-07, -4.56526e-07, 0.0),
    7: (0.0, -2.48178e-05, -1.79353e-06, -3.9055e-07, 0.0),
    17: (0.0, -9.71161e-05, -1.76591e-06, -4.40666e-08, -4e-09),
    18: (0.0, 2.02297e-05, -1.06127e-06, -1.47493e-07, -8.3294e-10),
}  # fmt: skip


def rows(d4, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-86.803, 0.69, (1.76802, 49.24)),  # 1
        (7.298, 3.1, None),
        (8.646, 2.0, (2.00179, 19.31)),
        (10.745, d4, None),
        (INF, 0.0, None),  # 5: stop
        (9.134, 1.8, (1.51633, 64.14)),
        (-100.0, 0.05, None),
        (29.474, 2.17, (1.497, 81.54)),
        (-15.791, 0.05, None),
        (8.353, 2.29, (1.85135, 40.1)),  # 10
        (-83.213, 0.5, (2.0033, 28.27)),
        (5.29, 1.1, None),
        (-253.21, 1.3, (1.497, 81.54)),
        (-17.719, d14, None),
        (-11.458, 0.74, (1.497, 81.54)),  # 15
        (111.808, d16, None),
        (18.823, 2.8, (1.63854, 55.38)),
        (-16.695, d18, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.5, None),  # 20
        (INF, 0.49, (1.51633, 64.14)),
        (INF, 0.36, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8049969B2/example-1")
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
