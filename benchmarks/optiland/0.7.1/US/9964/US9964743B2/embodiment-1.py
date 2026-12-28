"""US9964743B2/embodiment-1: zoom lens, 13 elements, 4 to 10.44 mm, f/1.6 to 2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d21, d24
    1: (4.0, 1.6, 36.87, 0.58, 39.42, 10.64, 7.61),
    2: (41.23, 2.8, 4.16, 25.47, 7.44, 7.79, 17.55),
    3: (152.0, 4.9, 1.13, 31.69, 1.8, 22.56, 2.2),
    4: (10.44, 2.2, 16.03, 13.02, 20.3, 12.47, 12.45),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-0.267885, -2.56132e-05, -5.61175e-08, -7.34706e-10),
    17: (-2.0, 2.7608e-05, -8.85679e-08, 0.0),
    22: (-2.03476, 2.60795e-05, -8.48223e-08, 0.0),
}  # fmt: skip


def rows(d7, d14, d21, d24):
    """Surfaces 1 to 26: radius, thickness, (index, Abbe number)."""
    return [
        (63.482, 1.25, (1.85478, 24.8)),  # 1
        (38.084, 4.58, (1.497, 81.5)),
        (273.739, 0.15, None),
        (40.53, 3.41, (1.59522, 67.7)),
        (164.674, 0.1, None),  # 5
        (34.366, 2.49, (1.59522, 67.7)),
        (72.388, d7, None),
        (85.399, 0.45, (2.001, 29.1)),
        (7.562, 4.01, None),
        (-30.399, 0.4, (1.91082, 35.3)),  # 10
        (24.397, 0.12, None),
        (14.948, 3.33, (1.95906, 17.5)),
        (-20.844, 0.4, (2.001, 29.1)),
        (96.24, d14, None),
        (INF, 0.34, None),  # 15: stop
        (12.978, 2.83, (1.58313, 59.4)),
        (168.207, 0.5, None),
        (17.489, 1.55, (1.72916, 54.7)),
        (60.02, 1.74, None),
        (20.062, 0.55, (1.85478, 24.8)),  # 20
        (9.095, d21, None),
        (15.613, 2.8, (1.55332, 71.7)),
        (-13.944, 0.5, (1.85478, 24.8)),
        (-21.413, d24, None),
        (INF, 1.44, (1.515, 70)),  # 25
        (INF, 3.8, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9964743B2/embodiment-1")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
