"""US8085478B2/embodiment-1: zoom lens, 7 elements, 4.43 to 20.85 mm, f/2.94 to 6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d11, d13
    1: (4.43, 2.94, 37.59, 13.0, 3.47, 4.19),
    2: (10.97, 5.14, 19.46, 3.3, 11.31, 3.88),
    3: (20.85, 6.0, 10.53, 0.17, 22.59, 3.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.67969, 9.52304e-04, -6.12005e-06, 1.59433e-07, -1.36767e-09, 0.0),
    5: (-1.15224, 1.76183e-03, 3.52146e-05, 1.84936e-06, -6.49465e-08, 1e-08),
}  # fmt: skip


def rows(d4, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 1.05, (1.84954, 40.1)),  # 1
        (5.155, 1.23, None),
        (7.963, 1.7, (1.94595, 18)),
        (15.503, d4, None),
        (3.83, 1.7, (1.84954, 40.1)),  # 5
        (35.088, 0.5, (1.80518, 25.4)),
        (3.228, 0.8, None),
        (11.664, 0.5, (1.69895, 30.1)),
        (5.759, 2.0, (1.7725, 49.6)),
        (-22.085, 0.5, None),  # 10
        (INF, d11, None),  # 11: stop
        (19.146, 1.42, (1.6968, 55.5)),
        (-56.741, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085478B2/embodiment-1")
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
