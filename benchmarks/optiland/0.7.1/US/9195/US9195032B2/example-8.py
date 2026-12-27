"""US9195032B2/example-8: zoom lens, 8 elements, 4.94 to 19.34 mm, f/2.05 to 4.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (4.94, 2.05, 40.575, 17.85, 3.1, 2.49, 2.39),
    2: (9.64, 3.26, None, 10.06, 1.32, 13.37, 1.07),
    3: (19.34, 4.88, None, 1.1, 3.88, 20.34, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -3.77568e-04, 9.9517e-06, -2.18102e-07, 2.52245e-09),
    2: (0.0, -9.59409e-04, 1.72985e-06, -2.39562e-07, 0.0),
    6: (0.0, -1.14666e-05, 3.16621e-07, 0.0, 0.0),
    8: (0.0, -2.2301e-04, -2.43373e-06, -1.92718e-08, 0.0),
    9: (0.0, 2.56903e-04, -3.06037e-06, 7.76664e-08, 0.0),
    18: (0.0, 6.61551e-04, -1.30525e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (-52.305, 0.71, (1.76802, 49.24)),  # 1
        (6.467, 2.16, None),
        (INF, 9.23, (1.801, 34.97)),
        (INF, 0.2, None),
        (29.807, 1.58, (1.92286, 20.88)),  # 5
        (132.862, d6, None),
        (INF, 0.5, None),  # 7: stop
        (7.246, 3.7, (1.497, 81.61)),
        (-19.668, 0.2, None),
        (11.75, 2.67, (1.51633, 64.14)),  # 10
        (-27.348, 0.7, (1.883, 40.76)),
        (5.959, 0.55, None),
        (7.727, 2.0, (1.497, 81.61)),
        (-16.318, d14, None),
        (26.921, 1.3, (1.51633, 64.14)),  # 15
        (7.261, d16, None),
        (47.587, 1.53, (1.7432, 49.34)),
        (-17.513, d18, None),
        (INF, 0.3, (1.51633, 64.14)),
        (INF, 0.4, None),  # 20
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9195032B2/example-8")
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
