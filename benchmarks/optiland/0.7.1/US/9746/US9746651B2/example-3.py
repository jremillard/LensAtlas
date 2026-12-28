"""US9746651B2/example-3: zoom lens, 18 elements, 1 to 20.003 mm, f/1.6 to 4.71. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d16, d18, d27, d29
    1: (1.0002, 1.60125, 18.5847, 0.0639, 3.0712, 0.1148, 1.136, 0.2543),
    2: (4.4727, 3.60835, 4.4258, 1.9037, 1.2314, 0.1148, 1.0567, 0.3336),
    3: (20.0029, 4.7073, 0.9966, 2.5225, 0.2657, 0.4617, 0.1019, 1.2884),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, 6.40725e-02, -3.02682e-02, -1.29522e-02),
    12: (0.0, 4.89393e-02, -1.27823e-02, -2.79861e-02),
    17: (0.0, -1.697e-01, -5.4622e-03, -1.32632e-01),
    21: (0.0, 1.30869e-01, 0.0, 0.0),
    26: (0.0, 1.76394e-03, -2.2085e-03, -4.28387e-04),
    27: (0.0, 2.01845e-02, -7.59559e-03, 8.54458e-04),
}  # fmt: skip


def rows(d8, d16, d18, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (9.2737, 0.1723, (1.80518, 25.5)),  # 1
        (5.0675, 0.0011, (1.56732, 42.8)),
        (5.0675, 0.6734, (1.437, 95.1)),
        (-27.4784, 0.023, None),
        (3.984, 0.5769, (1.497, 81.6)),  # 5
        (16.6622, 0.023, None),
        (3.0348, 0.471, (1.59282, 68.6)),
        (5.8882, d8, None),
        (3.327, 0.0804, (2.00069, 25.5)),
        (1.0428, 0.472, None),  # 10
        (-2.6494, 0.0689, (1.85135, 40.1)),
        (7.5011, 0.0115, None),
        (3.045, 0.4487, (1.95906, 17.5)),
        (-1.6662, 0.0011, (1.56732, 42.8)),
        (-1.6662, 0.0574, (1.881, 40.1)),  # 15
        (24.4151, d16, None),
        (-2.7096, 0.9166, (1.59201, 67)),
        (-1.3893, d18, None),
        (INF, 0.2018, None),  # 19: stop
        (-4.75, 0.3346, (1.4971, 81.6)),  # 20
        (-1.2841, 0.023, None),
        (-1.7576, 0.0894, (2.001, 29.1)),
        (2.5681, 0.0011, (1.56732, 42.8)),
        (2.5681, 1.1199, (1.497, 81.6)),
        (-1.4424, 0.023, None),  # 25
        (3.5611, 0.6915, (1.73077, 40.5)),
        (-2.7471, d27, None),
        (3.0943, 0.0574, (1.8155, 44.4)),
        (0.8599, d29, None),
        (1.2574, 0.0699, (2.001, 29.1)),  # 30
        (1.159, 0.1792, None),
        (INF, 0.1723, (1.5168, 64.2)),
        (INF, 0.4583, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9746651B2/example-3")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
