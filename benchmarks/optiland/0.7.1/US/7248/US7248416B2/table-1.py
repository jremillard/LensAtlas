"""US7248416B2/table-1: zoom lens, 18 elements, 12.3 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d11, d16, d22, d30; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 26.74, 3.14, 10.21, 39.239832),
    2: (18.0, 4.0, 13.71, 6.11, 8.22, 44.923349),
    3: (34.5, 4.0, 2.5, 13.01, 2.2, 60.52207),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 1.2372e-05, -1.4118e-08, 1.442e-11, -4.7374e-15),
    9: (-1.0, 1.1888e-05, -6.3772e-08, 6.2109e-11, 4.7949e-13),
    28: (-1.0, -2.2881e-05, -3.4462e-09, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d16, d22, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (85.912, 2.5, (1.7432, 49.3)),  # 1: stop
        (24.22, 5.11, None),
        (48.112, 1.7, (1.72916, 54.7)),
        (21.41, 6.08, None),
        (478.645, 1.94, (1.6, 38.5)),  # 5
        (-478.645, 4.72, None),
        (-164.558, 1.8, (1.804, 46.6)),
        (33.368, 0.1, (1.52972, 42.7)),
        (33.368, 2.05, None),
        (29.351, 3.29, (1.5694, 42.3)),  # 10
        (139.546, d11, None),
        (45.047, 1.0, (1.84666, 23.8)),
        (15.951, 4.14, (1.55555, 47.3)),
        (-74.903, 0.13, None),
        (24.131, 3.82, (1.59016, 39.5)),  # 15
        (-45.596, d16, None),
        (-56.686, 2.23, (1.805, 25.4)),
        (-13.955, 1.0, (1.79904, 40.6)),
        (63.472, 1.15, None),
        (-28.212, 1.0, (1.804, 46.6)),  # 20
        (15.849, 2.82, (1.76588, 26.8)),
        (-68.953, d22, None),
        (37.898, 4.55, (1.497, 81.6)),
        (-19.279, 0.11, None),
        (-116.02, 5.03, (1.48749, 70.2)),  # 25
        (-13.72, 1.0, (1.80518, 25.4)),
        (-127.012, 0.44, None),
        (-88.633, 0.1, (1.52972, 42.7)),
        (-88.633, 2.92, (1.48749, 70.2)),
        (-23.39, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7248416B2/table-1")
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
