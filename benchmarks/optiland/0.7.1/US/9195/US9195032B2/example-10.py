"""US9195032B2/example-10: zoom lens, 9 elements, 4.58 to 17.67 mm, f/2.06 to 4.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d19
    1: (4.58, 2.06, 42.465, 18.72, 3.82, 2.99, 1.79),
    2: (8.9, 3.26, None, 10.71, 2.61, 12.94, 1.06),
    3: (17.67, 4.92, None, 1.66, 4.6, 20.29, 0.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 8.02335e-05, -1.22144e-06, 1.56276e-08, -1.18185e-10),
    2: (-0.381, -1.7464e-04, -1.56968e-06, 1.98476e-08, -6.03739e-10),
    8: (-0.31, -6.99639e-05, 1.62806e-07, 1.23244e-08, 0.0),
    9: (0.0, 1.31566e-04, -1.80279e-08, 1.3e-08, 0.0),
    16: (0.0, 2.46234e-04, -6.33452e-06, 3.86311e-07, 0.0),
    17: (0.0, 2.31935e-04, -4.77549e-06, -2.39171e-07, 2.15321e-09),
    18: (0.0, -6.23737e-04, 2.24258e-05, -1.07557e-06, 0.0),
    19: (0.0, 6.10677e-04, 2.86846e-05, -2.10458e-06, 2.60906e-08),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (-28.431, 0.7, (1.74156, 49.21)),  # 1
        (7.498, 2.52, None),
        (INF, 9.6, (1.834, 37.18)),
        (INF, 0.2, None),
        (23.587, 1.4, (1.94595, 17.94)),  # 5
        (48.81, d6, None),
        (INF, 0.44, None),  # 7: stop
        (7.803, 2.7, (1.58253, 59.32)),
        (-99.626, 0.2, None),
        (8.542, 1.38, (1.51633, 64.14)),  # 10
        (10.2, 0.5, (1.84666, 23.78)),
        (5.59, 0.88, None),
        (12.617, 0.5, (1.64769, 33.79)),
        (6.926, 1.9, (1.58313, 59.38)),
        (-33.63, d15, None),  # 15
        (34.163, 0.6, (1.58253, 59.32)),
        (7.376, d17, None),
        (27.5, 2.32, (1.53071, 55.69)),
        (-7.809, d19, None),
        (INF, 0.3, (1.51633, 64.14)),  # 20
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.53, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9195032B2/example-10")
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
