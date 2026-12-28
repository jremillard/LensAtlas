"""US8208205B2/embodiment-4: zoom lens, 6 elements, 6.45 to 18.38 mm, f/3.29 to 5.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13
    1: (6.45, 3.29, 31.0, 13.19, 8.58, 0.525392),
    2: (12.42, 4.44, 17.33, 3.57, 12.71, 0.541154),
    3: (18.38, 5.6, 11.9, 0.2, 16.84, 0.553244),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.651078, 5.99883e-06, 9.87589e-07, -9.60329e-08, 1.02367e-09),
    6: (-0.0085286, 1.93556e-04, 4.40058e-05, 5.23607e-08, 2.92166e-07),
    7: (0.0, 2.0506e-03, 0.0, 0.0, 0.0),
    9: (-0.622161, 1.38996e-03, 1.75786e-04, -7.84165e-06, 4.4618e-06),
}  # fmt: skip


def rows(d5, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-75.457, 0.6, (1.919, 35.8)),  # 1
        (7.149, 0.1, (1.52421, 51.4)),
        (6.602, 1.35, None),
        (10.028, 1.3, (2.0196, 21.5)),
        (25.787, d5, None),  # 5
        (4.812, 1.9, (1.80139, 45.5)),  # 6: stop
        (-18.302, 0.06, None),
        (-189.394, 0.9, (1.84666, 23.8)),
        (5.368, 0.89, None),
        (-6.906, 0.7, (1.59201, 67)),  # 10
        (-4.982, d11, None),
        (INF, 1.94, (1.51633, 64.1)),
        (INF, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-4")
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
