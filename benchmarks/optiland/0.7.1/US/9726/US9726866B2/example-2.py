"""US9726866B2/example-2: zoom lens, 13 elements, 3.9 to 115.42 mm, f/1.85 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d16, d22, d25, d27
    1: (3.9, 1.85, 35.23, 0.83, 38.98, 6.55, 12.11, 7.93, 0.993834),
    2: (42.44, 2.94, 3.71, 33.21, 6.6, 3.86, 7.59, 15.15, 0.991053),
    3: (115.42, 3.3, 1.37, 38.15, 1.66, 3.09, 16.35, 7.15, 0.988195),
}

ASPHERES = {  # surface: K, A4, A6
    17: (-0.248235, -1.62827e-05, -1.20469e-07),
    21: (-5.8865, 3.74746e-05, -5.23611e-07),
}  # fmt: skip


def rows(d7, d15, d16, d22, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (156.468, 1.65, (1.8061, 33.3)),  # 1
        (48.625, 5.92, (1.437, 95.1)),
        (-179.01, 0.17, None),
        (65.127, 2.83, (1.497, 81.5)),
        (432.018, 0.17, None),  # 5
        (35.27, 4.29, (1.59522, 67.7)),
        (139.631, d7, None),
        (220.919, 0.66, (1.883, 40.8)),
        (7.915, 3.1, None),
        (487.28, 0.6, (2.00069, 25.5)),  # 10
        (50.122, 1.3, None),
        (-21.009, 0.6, (1.91082, 35.3)),
        (42.671, 0.17, None),
        (23.455, 2.02, (2.10205, 16.8)),
        (-73.508, d15, None),  # 15
        (INF, d16, None),  # 16: stop
        (11.018, 3.24, (1.58313, 59.4)),
        (-217.714, 3.64, None),
        (-97.507, 0.6, (1.8061, 33.3)),
        (12.376, 0.52, None),  # 20
        (18.354, 2.21, (1.55332, 71.7)),
        (-29.919, d22, None),
        (15.788, 3.01, (1.59522, 67.7)),
        (-14.064, 0.6, (1.90366, 31.3)),
        (-29.892, d25, None),  # 25
        (INF, 1.97, (1.51633, 64.1)),
        (INF, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9726866B2/example-2")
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
