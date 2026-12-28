"""US8498057B2/embodiment-2: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.3 to 6.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.3, 42.5, 16.691, 2.88, 3.598, 0.591415),
    2: (10.3, 4.9, 21.9, 5.677, 9.818, 2.907, 0.590409),
    3: (22.7, 6.6, 10.2, 0.479, 22.846, 1.8, 0.588641),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.047e-05, -5.818e-06, 5.537e-07, -1.009e-08),
    4: (0.0, -3.181e-04, -5.41e-06, 4.945e-07, -1.338e-08),
    9: (0.0, -1.603e-03, 1.063e-04, -3.707e-05, 2.745e-06),
    10: (0.0, -2.071e-04, 3.795e-04, -1.024e-04, 9.877e-06),
    11: (0.0, 2.736e-04, -1.511e-05, 1.386e-06, -3.258e-08),
    12: (0.0, 7.275e-04, -3.865e-05, 2.359e-06, -4.801e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (-135.138, 0.7, (1.72916, 54.7)),  # 1
        (6.798, 1.696, None),
        (13.444, 2.019, (1.6355, 23.9)),
        (47.758, d4, None),
        (INF, 0.55, None),  # 5: stop
        (5.832, 2.474, (1.883, 40.8)),
        (-13.646, 0.6, (1.92286, 20.9)),
        (41.779, 0.1, None),
        (7.223, 1.0, (1.60641, 27.2)),
        (3.784, d10, None),  # 10
        (64.052, 1.79, (1.54358, 55.7)),
        (-11.426, d12, None),
        (INF, 0.3, (1.5168, 64.2)),
        (INF, 0.56, None),
        (INF, 0.5, (1.5168, 64.2)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8498057B2/embodiment-2")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
