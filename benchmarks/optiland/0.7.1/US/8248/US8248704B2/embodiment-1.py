"""US8248704B2/embodiment-1: zoom lens, 14 elements, 1 to 58.43 mm, f/2.02 to 5.27. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20
    1: (1.0, 2.02, 32.43, 0.48, 14.56, 0.39, 4.23),
    2: (12.06, 2.72, 3.02, 11.32, 3.73, 3.82, 0.8),
    3: (58.43, 5.27, 0.62, 14.02, 1.02, 0.61, 4.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.59564, -7.3901e-04, 1.33976e-04, -4.30989e-05, 4.35545e-06),
    14: (-1.97071, -5.89834e-04, -5.77593e-06, -5.8249e-06, 0.0),
    20: (-18.6048, -2.82783e-04, -3.50267e-04, 2.08345e-05, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (21.815, 0.58, (1.84666, 23.8)),  # 1
        (12.127, 2.03, (1.497, 81.5)),
        (-220.967, 0.08, None),
        (12.445, 1.46, (1.804, 46.6)),
        (37.656, d5, None),  # 5
        (12.67, 0.28, (1.883, 40.8)),
        (1.787, 0.86, None),
        (-3.096, 0.28, (1.883, 40.8)),
        (10.475, 0.08, None),
        (5.947, 0.75, (1.92286, 18.9)),  # 10
        (-12.992, d11, None),
        (INF, 0.24, None),  # 12: stop
        (8.591, 1.28, (1.58313, 59.4)),
        (-6.285, 0.09, None),
        (12.198, 1.08, (1.53927, 64.7)),  # 15
        (-3.745, 0.28, (1.84666, 23.8)),
        (-7.19, d17, None),
        (-5.797, 0.67, (1.62987, 30.5)),
        (-3.046, 0.39, (1.58313, 59.4)),
        (9.509, d20, None),  # 20
        (13.123, 0.6, (1.48749, 70.2)),
        (-9.36, 0.08, None),
        (4.237, 0.33, (1.84666, 23.8)),
        (2.347, 0.2, None),
        (3.68, 0.68, (1.6968, 55.5)),  # 25
        (-25.645, 1.1, None),
        (INF, 1.04, (1.51633, 64.2)),
        (INF, 1.02, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8248704B2/embodiment-1")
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
