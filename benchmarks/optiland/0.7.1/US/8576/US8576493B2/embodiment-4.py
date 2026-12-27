"""US8576493B2/embodiment-4: zoom lens, 6 elements, 17.299 to 32.281 mm, f/4.19 to 5.7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d2, d4, d12
    1: (17.2994, 4.19061, 35.0103, 7.6167, 32.2539, 28.386509),
    2: (23.6313, 4.97062, None, 8.006, 17.5438, 33.350568),
    3: (32.2811, 5.69657, None, 8.3638, 6.5072, 40.098091),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.12574e-06, -1.70307e-07, 3.24878e-09, -2.05644e-11),
    4: (0.0, -1.57042e-05, -1.43458e-07, 2.4373e-09, -1.74973e-11),
    9: (0.0, -2.41672e-04, -3.68593e-06, 2.256e-07, -4.72564e-09),
    12: (0.0, -1.00644e-05, -1.00172e-06, 1.04753e-07, -1.63555e-09),
}  # fmt: skip


def rows(d2, d4, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (350.0, 1.2, (1.7725, 49.6)),  # 1
        (16.188, d2, None),
        (50.9363, 2.1, (1.63193, 23.4)),
        (864.3776, d4, None),
        (INF, 1.2, None),  # 5: stop
        (14.4588, 0.8, (1.834, 37.3)),
        (8.2105, 3.2419, (1.72916, 54.7)),
        (116.8469, 7.5937, None),
        (-11.9089, 1.3254, (1.5436, 56)),
        (-8.7806, 0.4728, None),  # 10
        (-21.5152, 1.0, (1.63193, 23.4)),
        (-71.7714, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8576493B2/embodiment-4")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
