"""US7256946B2/embodiment-3: zoom lens, 13 elements, 4.14 to 32.04 mm, f/2.9 to 3.93. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d18, d22, d24, d26
    1: (4.14, 2.9, 1.0, 16.819, 1.0, 1.5, 2.332, 1.099558),
    2: (11.5, 3.2, 14.186, 5.475, 1.79, 6.752, 3.814, 1.09839),
    3: (32.04, 3.93, 33.13, 2.066, 2.535, 15.163, 1.757, 1.098238),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-1.0, 2.64228e-04, 1.57731e-06, 2.09852e-08, 5.19983e-10),
    14: (-1.0, -7.46522e-05, -7.92592e-06, 3.71638e-07, -7.5909e-09),
    15: (-1.0, 4.3012e-05, -7.15992e-06, 3.98935e-07, -8.02881e-09),
    22: (-1.0, 4.57512e-04, -3.7826e-06, 1.56296e-06, -7.95595e-08),
}  # fmt: skip


def rows(d5, d12, d18, d22, d24, d26):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (50.026, 1.0, (1.84666, 23.8)),  # 1
        (35.916, 4.99, (1.48749, 70.2)),
        (611.936, 0.1, None),
        (40.655, 3.03, (1.497, 81.5)),
        (104.083, d5, None),  # 5
        (84.311, 1.3, (1.83481, 42.7)),
        (8.276, 1.56, None),
        (10.11, 1.25, (1.805, 40.7)),
        (6.685, 3.82, None),
        (-18.173, 2.62, (1.84666, 23.8)),  # 10
        (-7.553, 1.37, (1.7725, 49.6)),
        (-35.161, d12, None),
        (INF, 0.8, None),  # 13: stop
        (8.991, 4.0, (1.5254, 70.4)),
        (-19.349, 0.1, None),  # 15
        (40.392, 3.04, (1.497, 81.5)),
        (-9.908, 2.17, (1.84666, 23.8)),
        (-13.073, d18, None),
        (-21.337, 2.36, (1.48749, 70.2)),
        (-9.221, 1.03, None),  # 20
        (-7.233, 1.0, (1.83824, 24.8)),
        (300.0, d22, None),
        (19.995, 2.58, (1.5168, 64.2)),
        (-17.691, d24, None),
        (INF, 1.22, (1.5168, 64.2)),  # 25
        (INF, d26, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7256946B2/embodiment-3")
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
