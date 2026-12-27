"""US10585267B2/example-4: zoom lens, 14 elements, 12.249 to 97.922 mm, f/4.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d11, d13, d14, d21, d24
    1: (12.249, 4.08, 0.7, 3.815, 22.349, 9.28, 1.292, 6.483),
    2: (34.004, 4.082, 15.816, 4.95, 6.671, 5.196, 8.37, 18.065),
    3: (97.922, 4.084, 46.062, 6.457, 2.303, 1.3, 13.696, 24.123),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -1.3424e-05, 5.6771e-08, 7.7876e-11, -8.1659e-13, 1.2937e-15),
    7: (0.0, -4.25e-05, -2.3025e-08, -2.8838e-09, 2.688e-11, -1.2108e-13),
    12: (0.0, -9.5001e-06, 2.2724e-08, -5.3995e-11, 2.5919e-11, -1.7301e-13),
    13: (0.0, -1.5697e-05, 4.7395e-09, 1.1966e-09, -1.1649e-12, -3.5465e-14),
    15: (0.0, -2.5991e-05, 2.342e-08, 2.2631e-12, -4.4168e-13, 0.0),
    16: (0.0, 2.3013e-05, 1.3235e-08, 1.312e-10, -4.8165e-13, 0.0),
    22: (0.0, -8.0323e-06, 4.7616e-08, 4.3976e-11, -1.2212e-12, 6.888e-15),
    25: (0.0, 4.081e-05, -1.277e-07, 3.3658e-10, -1.1136e-13, 0.0),
    26: (0.0, 4.8962e-05, -1.8533e-07, 3.8538e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d14, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (69.849, 1.8, (2.001, 29.13)),  # 1
        (52.305, 7.499, (1.497, 81.61)),
        (337.705, 0.102, None),
        (56.921, 5.623, (1.497, 81.61)),
        (270.058, d5, None),  # 5
        (208.403, 1.2, (1.80139, 45.45)),
        (12.544, 6.999, None),
        (-33.599, 2.525, (1.6968, 55.53)),
        (204.269, 0.549, None),
        (49.092, 3.257, (1.85478, 24.8)),  # 10
        (-42.758, d11, None),
        (-21.692, 0.9, (1.497, 81.61)),
        (627.847, d13, None),
        (INF, d14, None),  # 14: stop
        (18.377, 6.0, (1.61881, 63.85)),  # 15
        (-49.156, 0.1, None),
        (32.586, 4.5, (1.497, 81.61)),
        (-66.83, 0.204, None),
        (217.302, 0.85, (1.91082, 35.25)),
        (11.853, 6.776, (1.497, 81.61)),  # 20
        (-36.983, d21, None),
        (98.423, 1.47, (1.80139, 45.45)),
        (12.622, 2.1, (1.8081, 22.76)),
        (18.087, d24, None),
        (50.528, 5.026, (1.497, 81.61)),  # 25
        (-39.494, 15.485, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10585267B2/example-4")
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
