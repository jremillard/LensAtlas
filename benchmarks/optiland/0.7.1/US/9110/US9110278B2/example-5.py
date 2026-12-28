"""US9110278B2/example-5: zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d16, d31
    1: (11.3, 4.1, 62.42, 38.24, 4.45, 38.818094),
    2: (18.0, 4.1, 50.24, 12.09, 4.92, 52.458087),
    3: (23.3, 4.1, 42.88, 2.0, 5.49, 63.325145),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.0, 1.13417e-05, -1.81623e-08, 9.88199e-12, 2.9456e-15, -4.09193e-18, 0.0),
    4: (-1.20063, -1.8406e-05, 6.29694e-08, 2.25242e-12, -1.81953e-13, 1.4086e-16, 0.0),
    6: (-0.875669, 1.49897e-05, -5.16486e-08, 3.27081e-10, -8.48991e-13, 1.14217e-15, -7.2533e-20),
    31: (11.6406, 2.90717e-05, 8.11969e-08, -2.52083e-10, 3.27569e-12, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d16, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (56.312, 3.5, (1.7725, 49.6)),  # 1
        (38.244, 4.47, None),
        (38.87, 3.5, (1.58313, 59.4)),
        (15.593, 16.34, None),
        (99.417, 2.8, (1.854, 40.4)),  # 5
        (42.615, 7.83, None),
        (-776.355, 2.0, (1.59522, 67.7)),
        (28.871, 7.16, None),
        (-87.686, 1.7, (1.59522, 67.7)),
        (42.873, 1.96, None),  # 10
        (44.127, 7.02, (1.883, 40.8)),
        (-95.316, d12, None),
        (INF, 0.5, None),  # 13: stop
        (23.763, 1.0, (1.91082, 35.3)),
        (13.492, 5.71, (1.6398, 34.5)),  # 15
        (217.234, d16, None),
        (74.209, 4.53, (1.54814, 45.8)),
        (-24.27, 0.15, None),
        (-26.867, 0.9, (1.91082, 35.3)),
        (87.166, 0.15, None),  # 20
        (26.548, 4.05, (1.59551, 39.2)),
        (-169.73, 1.5, None),
        (INF, 0.0, None),
        (62.658, 0.9, (1.83481, 42.7)),
        (12.87, 4.64, (1.497, 81.5)),  # 25
        (53.585, 0.15, None),
        (21.447, 6.3, (1.497, 81.5)),
        (-20.357, 0.15, None),
        (-32.621, 0.9, (1.7725, 49.6)),
        (14.904, 6.72, (1.58313, 59.4)),  # 30
        (-45.303, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9110278B2/example-5")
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
