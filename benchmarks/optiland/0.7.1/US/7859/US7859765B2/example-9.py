"""US7859765B2/example-9: zoom lens, 8 elements, 6.46 to 18.7 mm, f/3.37 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d15, d17
    1: (6.46, 3.37, 34.025, 0.4, 12.29, 10.2, 1.01),
    2: (10.9, 4.36, None, 3.66, 4.78, 10.73, 4.73),
    3: (18.7, 6.0, None, 0.99, 0.6, 11.34, 10.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.024, 1.70072e-04, 5.04323e-06, 1.47597e-07, -1.76747e-09),
    5: (0.0, 3.90268e-04, -9.13537e-06, 1.67246e-06, 0.0),
    6: (0.0, 2.39852e-04, -1.57725e-05, 1.97072e-06, 0.0),
    9: (0.0, -6.51307e-05, 1.28635e-05, -1.34323e-06, 5.12631e-08),
    11: (0.0, 1.4169e-04, 2.43034e-06, 6.60052e-07, 0.0),
    12: (0.0, 7.51383e-04, -4.90855e-06, 3.96495e-06, -8.30497e-08),
    16: (0.0, 3.49376e-04, 3.80029e-07, 1.98719e-06, -5.63213e-08),
}  # fmt: skip


def rows(d6, d9, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 0.7, (1.90366, 31.32)),  # 1
        (9.671, 1.3, None),
        (INF, 6.1, (1.883, 40.8)),
        (INF, 0.2, None),
        (49.879, 1.5, (1.80139, 45.45)),  # 5
        (-19.966, d6, None),
        (-17.951, 0.8, (1.883, 40.76)),
        (8.378, 1.54, (1.82114, 24.06)),
        (-305.609, d9, None),
        (INF, -0.5, None),  # 10: stop
        (6.506, 2.3, (1.883, 40.8)),
        (8.0, 1.0, None),
        (16.763, 2.5, (1.60738, 56.81)),
        (-5.076, 0.6, (1.92286, 20.88)),
        (-9.625, d15, None),  # 15
        (-4.863, 1.0, (1.497, 81.54)),
        (-7.0, d17, None),
        (INF, 0.5, (1.53996, 59.45)),
        (INF, 0.27, None),
        (INF, 0.4, (1.51633, 64.14)),  # 20
        (INF, 0.31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7859765B2/example-9")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
