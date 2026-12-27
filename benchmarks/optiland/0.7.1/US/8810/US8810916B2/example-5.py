"""US8810916B2/example-5: zoom lens, 10 elements, 8.75 to 42.88 mm, f/4.76 to 7.49. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d11, d14, d16
    1: (8.75, 4.76, 35.035, 0.32, 8.86, 11.35, 0.63, 4.61),
    2: (18.98, 5.21, None, 5.84, 3.34, 6.52, 6.27, 3.82),
    3: (42.88, 7.49, None, 8.65, 0.53, 0.32, 14.17, 2.11),
}

ASPHERES = {  # surface: K, A4, A6
    3: (0.0, 8.10896e-06, 0.0),
    10: (-1.129, -1.19491e-04, 0.0),
    12: (0.0, -1.19231e-04, 1.91009e-06),
}  # fmt: skip


def rows(d3, d8, d11, d14, d16):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (20.159, 0.69, (1.92286, 20.88)),  # 1
        (13.693, 1.93, (1.7432, 49.34)),
        (-169.79, d3, None),
        (271.47, 0.63, (1.883, 40.76)),
        (7.53, 1.81, None),  # 5
        (-11.35, 0.63, (1.804, 46.57)),
        (5.768, 1.66, (1.84666, 23.78)),
        (84.709, d8, None),
        (INF, 0.63, None),  # 9: stop
        (17.4, 1.17, (1.58913, 61.14)),  # 10
        (-17.212, d11, None),
        (17.989, 2.62, (1.497, 81.54)),
        (-6.333, 0.95, (1.84666, 23.78)),
        (-9.448, d14, None),
        (-55.557, 0.84, (1.883, 40.76)),  # 15
        (10.536, d16, None),
        (26.514, 2.25, (1.744, 44.78)),
        (-18.309, 15.88, None),
        (INF, 1.13, (1.51633, 64.14)),
        (INF, 1.18, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8810916B2/example-5")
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
