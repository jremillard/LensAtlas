"""US9170407B2/example-4: zoom lens, 9 elements, 4.56 to 52.65 mm, f/3.6 to 7.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, d3, d9, d16, d18
    1: (4.56, 3.6, 0.33, 15.38, 3.66, 2.64),
    2: (24.81, 5.34, 11.63, 2.92, 5.91, 7.64),
    3: (52.65, 7.19, 14.83, 0.55, 16.87, 3.2),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (28.225, 1.60727e-05, -3.00104e-08, 1.51936e-10),
    4: (-241.681, 1.87013e-04, -4.1091e-06, 2.21492e-08),
    5: (-0.669692, 8.56979e-04, 2.1172e-05, 2.71143e-07),
    11: (-0.795081, -9.34084e-05, -1.16738e-05, 0.0),
    12: (-14.7464, -3.54316e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (17.294, 0.65, (1.94595, 18)),  # 1
        (14.192, 3.56, (1.58913, 61.3)),
        (-125.103, d3, None),
        (-57.27, 0.5, (1.88202, 37.2)),
        (6.068, 2.44, None),  # 5
        (-33.0, 0.3, (1.7725, 49.6)),
        (16.427, 0.05, None),
        (9.373, 1.48, (1.95906, 17.5)),
        (30.494, d9, None),
        (INF, -0.2, None),  # 10: stop
        (4.766, 1.45, (1.59201, 67)),
        (-13.58, 0.1, None),
        (3.878, 1.16, (1.57501, 41.5)),
        (23.811, 0.3, (2.001, 29.1)),
        (3.083, 1.34, None),  # 15
        (INF, d16, None),
        (10.371, 1.67, (1.60311, 60.6)),
        (57.626, d18, None),
        (INF, 0.8, (1.51633, 64.1)),
        (INF, 1.04, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9170407B2/example-4")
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
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
print(json.dumps(out))
