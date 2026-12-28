"""US7982966B2/example-2: zoom lens, 12 elements, 4.76 to 16.83 mm, f/3.43 to 5.32. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d13, d19, d24, d28
    1: (4.76, 3.43, 1.2174, 7.8909, 6.9417, 5.709, 0.602425),
    2: (10.895, 4.38, 6.282, 2.8265, 3.3531, 9.2974, 0.601956),
    3: (16.8301, 5.32, 8.0585, 1.05, 1.1, 11.5506, 0.601675),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-4.8785, 4.8309e-05, -8.3247e-07, 1.715e-09, 4.4539e-11),
    10: (-10.0, 1.3364e-03, -5.0474e-05, 1.5973e-06, 1.2041e-08),
    14: (-0.555, 1.9519e-04, 1.4324e-05, 1.3179e-06, -6.5285e-09),
    21: (-0.7548, 3.9638e-04, 1.243e-07, 4.3306e-07, -2.1186e-08),
}  # fmt: skip


def rows(d8, d13, d19, d24, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (18.7424, 0.8, (1.94594, 17.98)),  # 1
        (9.3864, 1.95, None),
        (21.6083, 0.8, (1.94594, 17.98)),
        (12.2621, 1.95, None),
        (INF, 10.0, (1.883, 40.76)),  # 5
        (INF, 0.3, None),
        (16.8349, 2.6, (1.77377, 47.17)),
        (-17.3291, d8, None),
        (-30.3831, 0.8, (1.85135, 40.1)),
        (9.5012, 1.0, None),  # 10
        (-33.3537, 0.8, (1.816, 46.62)),
        (7.2272, 1.38, (1.94594, 17.98)),
        (51.7364, d13, None),
        (6.1623, 1.46, (1.58913, 61.25)),
        (-32.7052, 0.5, None),  # 15
        (INF, 0.5, None),  # 16: stop
        (16.2574, 1.85, (1.6516, 58.55)),
        (-3.7749, 0.8, (1.83481, 42.71)),
        (9.8126, d19, None),
        (11.0508, 2.15, (1.60602, 57.44)),  # 20
        (-11.7394, 0.2, None),
        (6.0262, 2.05, (1.497, 81.54)),
        (24.0461, 0.8, (1.92286, 20.88)),
        (5.4797, d24, None),
        (INF, 0.55, (1.54437, 70.51)),  # 25
        (INF, 0.4, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7982966B2/example-2")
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
