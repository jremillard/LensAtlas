"""US8184388B2/example-3: zoom lens, 10 elements, 6.521 to 30.989 mm, f/3.3 to 5.1. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d15, d17
    1: (6.5209, 3.3, 33.25325, 0.41, 7.79938, 4.11016, 3.51854),
    2: (14.0147, 4.4353, None, 4.27335, 4.09902, 9.42923, 3.35203),
    3: (30.9887, 5.098, None, 9.2354, 0.78643, 12.40227, 3.12005),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.3595, 1.8375e-05, 5.8109e-07, -2.034e-08, 1.9804e-10),
    4: (-71.6612, -3.0044e-04, 5.794e-05, -1.3391e-06, 9.2208e-09),
    5: (0.1289, 1.9042e-03, -1.4539e-04, 1.1891e-05, 4.426e-07),
    10: (-4.1034, 3.1675e-03, -2.7497e-05, 4.147e-05, -2.4844e-06),
    11: (5.0838, 3.2929e-03, 6.994e-05, 3.1589e-05, 1.2445e-06),
    16: (-4987.0414, 9.1682e-04, -1.2999e-04, 8.0596e-06, -1.9272e-07),
}  # fmt: skip


def rows(d3, d8, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (13.0936, 0.8, (1.84666, 23.78)),  # 1
        (9.5633, 3.07, (1.58233, 59.3)),
        (-156.7532, d3, None),
        (-14.0421, 0.7, (1.52542, 55.78)),
        (7.3019, 2.7913, None),  # 5
        (-5.6436, 0.41, (1.61772, 49.81)),
        (415.5818, 1.0824, (1.92286, 18.9)),
        (-17.5973, d8, None),
        (INF, -0.1, None),  # 9: stop
        (7.5909, 2.2203, (1.58233, 59.3)),  # 10
        (-19.1485, 0.2, None),
        (3.712, 1.4106, (1.48749, 70.23)),
        (4.6767, 0.4256, (1.63387, 23.38)),
        (6.9588, 0.4, (2.10224, 16.8)),
        (3.7589, d15, None),  # 15
        (57.566, 1.9, (1.53113, 55.8)),
        (-9.9437, d17, None),
        (INF, 0.5, (1.51633, 64.14)),
        (INF, 0.5, None),
        (INF, 0.5, (1.51633, 64.14)),  # 20
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8184388B2/example-3")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
