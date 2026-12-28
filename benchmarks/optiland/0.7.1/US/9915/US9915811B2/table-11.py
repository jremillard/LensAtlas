"""US9915811B2/table-11: zoom lens, 17 elements, 28.7 to 44.66 mm, f/4.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d9, d17, d24, d32
    1: (28.7, 4.6, 45.3, 25.639, 4.92, 20.866, 66.129494),
    2: (35.0, 4.6, 38.8, 15.262, 10.014, 14.202, 73.782171),
    3: (44.66, 4.6, 31.8, 5.791, 16.224, 5.816, 86.001681),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.674e-06, -4.322e-10, 7.364e-13, -2.496e-15),
    29: (0.0, -2.701e-06, 5.859e-10, -4.42e-13, 1.221e-14),
}  # fmt: skip


def rows(d9, d17, d24, d32):
    """Surfaces 1 to 32: radius, thickness, (index, Abbe number)."""
    return [
        (65.846, 2.16, (1.8061, 40.9)),  # 1
        (27.341, 0.2, (1.52972, 42.7)),
        (23.079, 7.84, None),
        (52.16, 1.65, (1.741, 52.7)),
        (29.806, 10.81, None),  # 5
        (-77.937, 1.9, (1.64, 60.1)),
        (48.71, 5.65, None),
        (55.331, 9.12, (1.59551, 39.2)),
        (-109.115, d9, None),
        (51.629, 4.77, (1.53172, 48.9)),  # 10
        (182.79, 2.15, None),
        (101.662, 1.5, (1.8, 29.9)),
        (27.218, 7.34, (1.58144, 40.7)),
        (-137.754, 6.226, None),
        (86.979, 3.44, (1.497, 81.6)),  # 15
        (-148.336, 1.74, None),
        (INF, d17, None),  # 17: stop
        (-96.136, 1.5, (1.83481, 42.7)),
        (36.406, 3.98, (1.69895, 30.1)),
        (-128.522, 1.08, None),  # 20
        (4320.238, 1.5, (1.834, 37.2)),
        (114.364, 0.58, None),
        (63.061, 1.77, (1.79504, 28.7)),
        (81.995, d24, None),
        (42.173, 5.0, (1.8044, 39.6)),  # 25
        (-1000.0, 1.5, (1.8061, 40.9)),
        (26.07, 10.84, (1.497, 81.6)),
        (-54.507, 0.75, None),
        (-1623.804, 0.2, (1.52972, 42.7)),
        (-1623.804, 1.5, (1.834, 37.2)),  # 30
        (37.653, 7.43, (1.497, 81.6)),
        (-83.132, d32, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9915811B2/table-11")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
