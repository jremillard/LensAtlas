"""US11150451B2/example-2: zoom lens, 14 elements, 51.5 to 242.51 mm, f/4.49 to 6.35. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d26
    1: (51.5, 4.49, 16.0, 2.003, 26.003, 21.26, 19.520722),
    2: (147.0, 5.33, 5.5, 30.544, 9.906, 10.791, 41.599481),
    3: (242.51, 6.35, 3.4, 36.912, 1.75, 2.282, 68.628891),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    14: (0.0, -7.36136e-06, -2.03409e-09, 1.41855e-11, -1.07528e-13),
}  # fmt: skip


def rows(d5, d12, d22, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (63.13584, 4.009, (1.5168, 63.9)),  # 1
        (169.41882, 0.15, None),
        (58.78287, 2.0, (1.90004, 36.3)),
        (35.74722, 7.264, (1.49782, 82.6)),
        (-369.04726, d5, None),  # 5
        (129.61183, 1.5, (1.48749, 70.3)),
        (44.54195, 5.235, None),
        (-87.39254, 1.5, (1.82128, 39.3)),
        (72.6304, 2.572, None),
        (-48.97929, 1.5, (1.755, 52.3)),  # 10
        (47.83568, 3.376, (1.80809, 22.7)),
        (-113.72334, d12, None),
        (INF, 1.0, None),  # 13: stop
        (28.0, 3.189, (1.59201, 67)),
        (83.02809, 0.15, None),  # 15
        (36.24963, 3.196, (1.49289, 69.9)),
        (264.57441, 12.166, None),
        (232.65896, 1.5, (2.001, 29.1)),
        (21.43772, 3.929, (1.49782, 82.6)),
        (-55.47598, 2.145, None),  # 20
        (75.79063, 2.613, (1.83238, 31.6)),
        (-129.42011, d22, None),
        (-64.66082, 2.812, (1.80809, 22.7)),
        (-30.79887, 3.516, None),
        (-26.32863, 1.5, (1.76127, 51.3)),  # 25
        (100.0, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11150451B2/example-2")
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
