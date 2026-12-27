"""US10816781B2/table-1: zoom lens, 17 elements, 4.43 to 346.502 mm, f/2 to 6.61. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d7, d15, d25, d28, d31, d33
    1: (4.43, 2.00257, 0.90176, 58.14079, 5.94269, 4.34707, 5.60788, 0.529831),
    2: (39.0, 4.19533, 63.00443, 16.93034, 20.40134, 6.9147, 1.93891, 0.529595),
    3: (346.502, 6.60712, 91.08694, 2.02752, 20.0, 23.79095, 0.5, 0.527914),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    17: (-0.9215, 6.8202e-06, 9.277e-08, 3.6522e-11, 0.0),
    18: (-0.665, 6.7762e-05, 2.5527e-08, 1.289e-10, 0.0),
    26: (0.0, -5.2516e-06, 2.2052e-06, -2.8016e-07, 1.0265e-08),
    29: (0.0, 1.7725e-06, -1.3037e-06, 6.7078e-08, 0.0),
}  # fmt: skip


def rows(d7, d15, d25, d28, d31, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (1098.9825, 1.8, (1.804, 46.5977)),  # 1
        (79.1099, 8.8106, (1.437001, 95.1004)),
        (-239.9403, 0.1, None),
        (82.2574, 6.1989, (1.496997, 81.6084)),
        (1523.9054, 0.1, None),  # 5
        (89.91, 5.6, (1.496997, 81.6084)),
        (768.6046, d7, None),
        (107.6966, 1.0, (1.83481, 42.7334)),
        (11.6443, 5.5064, None),
        (-25.3488, 0.7, (1.83481, 42.7334)),  # 10
        (92.8811, 0.1774, None),
        (24.8647, 3.3358, (1.92286, 20.8804)),
        (-36.0593, 0.9641, None),
        (-18.9977, 1.341, (1.83481, 42.7334)),
        (684.6171, d15, None),  # 15
        (INF, 0.75, None),  # 16: stop
        (17.1514, 3.005, (1.58913, 61.15)),
        (-67.5172, 1.1196, None),
        (20.6602, 3.2736, (1.496997, 81.6084)),
        (-54.9465, 0.1, None),  # 20
        (116.0203, 0.6, (1.834, 37.1838)),
        (14.8071, 1.3307, None),
        (2815.9221, 0.6, (1.720467, 34.708)),
        (21.6373, 4.3258, (1.603, 65.4413)),
        (-18.9606, d25, None),  # 25
        (44.9637, 1.8886, (1.6727, 32.1855)),
        (-37.2442, 0.6, (1.67, 57.3496)),
        (12.178, d28, None),
        (17.6808, 2.1729, (1.61875, 63.7334)),
        (-23.9691, 1.0, (1.846663, 23.7848)),  # 30
        (-75.0, d31, None),
        (INF, 0.8, (1.5168, 63.8807)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US10816781B2/table-1")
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
