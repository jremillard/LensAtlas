"""US11231566B2/example-1: zoom lens, 14 elements, 24.72 to 67.9 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d18, d20, d22, d26, d28
    1: (24.72, 4.0, 43.4, 2.0, 21.355, 1.63, 9.084, 6.556, 13.711, 0.1),
    2: (46.3, 4.25, None, 16.335, 7.927, 1.662, 9.053, 1.978, 30.988, 0.099),
    3: (67.9, 4.0, None, 29.807, 2.222, 1.111, 9.604, 1.0, 38.797, 0.099),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 6.25659e-06, -1.91556e-08, 2.52781e-11, -1.35238e-14),
    5: (-1.0, 2.80706e-05, 6.07832e-08, -2.35463e-11, 1.70671e-13),
    11: (0.0, -1.67018e-05, -1.56513e-09, 3.10565e-12, -5.19087e-13),
    20: (0.0, 4.64472e-06, -7.82369e-08, 6.72266e-10, -6.64718e-12),
    22: (0.0, 1.52142e-05, -5.80147e-09, -8.01313e-12, 3.2401e-14),
}  # fmt: skip


def rows(d3, d9, d18, d20, d22, d26, d28):
    """Surfaces 1 to 28: radius, thickness, (index, Abbe number)."""
    return [
        (55.56269, 2.09, (1.84666, 23.8)),  # 1
        (40.07848, 8.659, (1.755, 52.3)),
        (165.87769, d3, None),
        (305.23816, 2.0, (1.83357, 41.5)),
        (15.91291, 8.769, None),  # 5
        (-46.53317, 1.5, (1.49782, 82.6)),
        (47.28615, 0.15, None),
        (36.78652, 3.869, (2.0006, 25.5)),
        (-4410.9555, d9, None),
        (INF, 1.5, None),  # 10: stop
        (25.5, 5.056, (1.61881, 63.9)),
        (-55.83871, 1.974, None),
        (-29.70567, 2.979, (1.755, 52.3)),
        (-17.48858, 1.5, (1.91435, 31)),
        (-26.37061, 0.15, None),  # 15
        (30.89509, 1.5, (1.95375, 32.3)),
        (13.37829, 4.608, (1.59848, 57.2)),
        (-117.59347, d18, None),
        (297.46406, 1.5, (1.55332, 71.7)),
        (20.5363, d20, None),  # 20
        (143.35194, 6.018, (1.55332, 71.7)),
        (-24.59285, d22, None),
        (-42.73323, 4.479, (1.84666, 23.8)),
        (-25.30641, 0.331, None),
        (-31.61248, 1.5, (1.85026, 32.4)),  # 25
        (200.0, d26, None),
        (INF, 1.5, (1.5168, 64.1)),
        (INF, d28, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11231566B2/example-1")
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
    # From surface 26, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[25:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
