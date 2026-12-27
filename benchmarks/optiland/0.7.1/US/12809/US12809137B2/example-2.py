"""US12809137B2/example-2: zoom lens, 9 elements, 14.15 to 25.47 mm, f/5.16 to 6.73. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d7, d16, d18
    1: (14.15, 5.16, 20.11, 7.51, 18.97),
    2: (20.01, 5.91, 7.25, 7.64, 24.67),
    3: (25.47, 6.73, 1.5, 11.34, 27.98),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.4144228e-06, -4.0237638e-07, -1.4771692e-09, 2.4999494e-11),
    4: (0.0, -7.160889e-05, 3.1754587e-06, -2.0972651e-08, 6.3029066e-11),
    5: (0.0, -8.4320691e-05, 3.9763276e-06, -2.7712795e-08, 6.9669402e-11),
    17: (0.0, -3.0312463e-04, -3.6724154e-07, 1.1031744e-08, -1.0668581e-09),
    18: (0.0, -1.1704879e-04, -1.3119162e-06, 3.9493446e-08, -6.9261491e-10),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 18: radius, thickness, (index, Abbe number)."""
    return [
        (63.5646, 0.9998, (1.755, 52.32)),  # 1
        (13.6046, 0.1, (1.51876, 54.04)),
        (12.8339, 8.0407, None),
        (-57.4271, 0.6134, (1.53409, 55.87)),
        (86.1806, 2.1969, None),  # 5
        (29.0825, 2.453, (1.80518, 25.42)),
        (81.6358, d7, None),
        (21.3209, 2.5002, (1.64, 60.08)),
        (-307.5563, 4.9665, None),
        (INF, 2.2159, None),  # 10: stop
        (23.5669, 2.1243, (1.43875, 94.66)),
        (-42.1695, 0.0501, None),
        (22.2438, 1.5035, (2.0033, 28.27)),
        (-54.731, 0.1552, None),
        (-26.3701, 0.4989, (1.84666, 23.78)),  # 15
        (13.7741, d16, None),
        (-13.6908, 3.0447, (1.53409, 55.87)),
        (-10.0899, d18, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-2")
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
