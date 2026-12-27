"""US7460312B2/table-10: zoom lens, 7 elements, 8.1 to 23.15 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d9, d12, d16; F/4 is assumed, no result depends on it
    1: (8.1, 4.0, 15.88, 4.99, 3.13, 0.591368),
    2: (13.7, 4.0, 7.54, 10.93, 2.3, 0.590928),
    3: (23.15, 4.0, 2.4, 19.5, 1.3, 0.584736),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -4.6203e-05, -8.2348e-07, 3.7448e-08),
    4: (0.0, -1.8821e-04, -5.371e-07, -7.5388e-10),
    5: (0.0, -4.5726e-04, 3.248e-06, -9.7755e-07),
    6: (0.0, 1.0819e-04, 4.5225e-06, -7.8139e-07),
    10: (0.0, -5.0747e-05, 3.0417e-06, -5.3035e-08),
}  # fmt: skip


def rows(d4, d9, d12, d16):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (1290.007, 0.7, (1.883, 40.8)),  # 1: stop
        (8.454, 2.0, None),
        (19.527, 1.85, (1.83291, 24.1)),
        (-1000.0, d4, None),
        (6.416, 1.85, (1.58636, 60.9)),  # 5
        (-24.239, 0.1, None),
        (8.522, 1.6, (1.7725, 49.6)),
        (-16.422, 1.5, (1.8061, 33.3)),
        (3.905, d9, None),
        (47.492, 2.4, (1.688, 55.8)),  # 10
        (-12.987, 0.9, (1.6727, 32.1)),
        (-19.802, d12, None),
        (INF, 0.9, (1.51633, 64.1)),
        (INF, 0.51, None),
        (INF, 0.5, (1.51633, 64.1)),  # 15
        (INF, d16, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7460312B2/table-10")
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
