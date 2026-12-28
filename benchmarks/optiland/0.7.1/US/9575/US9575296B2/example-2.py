"""US9575296B2/example-2: zoom lens, 9 elements, 2.64 to 6.13 mm, f/1.24 to 1.79. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.64, 1.24, 48.65, 17.45, 3.77, 2.93),
    2: (4.04, 1.44, 36.62, 8.31, 2.32, 4.37),
    3: (6.13, 1.79, 26.08, 3.65, 0.15, 6.55),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.82666, -3.71954e-04, -5.91269e-06, 2.16802e-07, -1.31069e-08),
    10: (-67.0555, 1.07505e-04, 4.77452e-06, -2.35776e-08, -2.80096e-09),
    15: (0.0, -4.49192e-04, -1.19662e-05, 5.93493e-09, -1.15904e-08),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (24.997, 1.0, (2.001, 29.1)),  # 1
        (7.524, 6.23, None),
        (-21.024, 0.7, (1.6968, 55.5)),
        (35.907, 1.23, None),
        (33.508, 0.7, (1.83481, 42.7)),  # 5
        (19.3, 2.7, (1.94595, 18)),
        (-577.343, d7, None),
        (INF, d8, None),  # 8: stop
        (9.887, 2.82, (1.55332, 71.7)),
        (-57.903, 0.15, None),  # 10
        (12.063, 4.3, (1.43387, 95.1)),
        (-9.369, 0.15, None),
        (42.105, 0.6, (1.80518, 25.4)),
        (7.286, 0.85, None),
        (9.899, 3.2, (1.85135, 40.1)),  # 15
        (-6.282, 0.7, (1.71736, 29.5)),
        (11.959, d17, None),
        (INF, 2.0, (1.52, 61.4)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9575296B2/example-2")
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
