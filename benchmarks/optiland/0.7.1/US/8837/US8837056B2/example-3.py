"""US8837056B2/example-3: zoom lens, 13 elements, 1 to 3.45 mm, f/4.66 to 6.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d5, d10, d16, d18, d23
    1: (1.0, 4.66, 0.285, 0.286, 0.263, 0.115, 0.336219),
    2: (2.0, 5.27, 0.581, 0.125, 0.257, 0.121, 0.545485),
    3: (3.45, 6.48, 0.723, 0.028, 0.298, 0.08, 0.913494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (0.0, -3.91591e+00, -6.36994e+01, 6.22255e+03, -1.58779e+05),
    19: (0.0, -4.72994e+00, 0.0, 0.0, 0.0),
    20: (0.0, -7.75169e+00, -2.04868e+02, 1.31859e+04, -3.39909e+05),
}  # fmt: skip


def rows(d5, d10, d16, d18, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (1.499, 0.027, (1.8061, 33.27)),  # 1
        (0.878, 0.116, (1.497, 81.61)),
        (-2.145, 0.004, None),
        (1.101, 0.051, (1.497, 81.61)),
        (1.74, d5, None),  # 5
        (-2.908, 0.021, (1.7859, 43.93)),
        (0.241, 0.055, (1.8467, 23.78)),
        (0.767, 0.036, None),
        (-0.523, 0.018, (1.8348, 42.72)),
        (-8.838, d10, None),  # 10
        (INF, 0.018, None),  # 11: stop
        (0.882, 0.046, (1.9037, 31.31)),
        (-0.838, 0.005, None),
        (0.456, 0.064, (1.497, 81.61)),
        (-0.523, 0.013, (1.8467, 23.78)),  # 15
        (0.942, d16, None),
        (0.743, 0.053, (1.4875, 70.44)),
        (-0.662, d18, None),
        (-8.903, 0.016, (1.5533, 71.68)),
        (0.301, 0.231, None),  # 20
        (0.529, 0.101, (1.5927, 35.45)),
        (-0.536, 0.016, (1.883, 40.8)),
        (3.417, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8837056B2/example-3")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
