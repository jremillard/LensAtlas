"""US12591121B2/example-4: zoom lens, 23 elements, 206 to 679.001 mm, f/5.77 to 8.06. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d26, d31, d34, d38
    1: (206.0, 5.768, 5.85, 26.753, 73.789, 4.2, 2.5, 22.402, 67.774),
    2: (338.504, 5.779, 3.55, 52.931, 47.61, 5.635, 3.988, 22.797, 64.456),
    3: (679.001, 8.061, 1.78, 60.68, 1.0, 9.746, 16.199, 55.544, 54.249),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    35: (0.0, 1.44736e-06, 7.44821e-10, 6.68958e-13, -1.03489e-15),
}  # fmt: skip


def rows(d7, d15, d26, d31, d34, d38):
    """Surfaces 1 to 40: radius, thickness, (index, Abbe number)."""
    return [
        (199.65699, 5.5, (1.48749, 70.32)),  # 1
        (870.00053, 0.2, None),
        (125.74649, 10.0, (1.496997, 81.61)),
        (-6240.6889, 25.0, None),
        (135.83992, 7.1, (1.496997, 81.61)),  # 5
        (-597.25343, 2.0, (1.806099, 33.27)),
        (158.15411, d7, None),
        (228.5547, 6.0, (1.84666, 23.8)),
        (-109.51878, 1.5, (1.603, 65.44)),
        (57.52324, 1.524, None),  # 10
        (64.67604, 4.8, (1.80809, 22.74)),
        (-169.80932, 1.2, (1.85026, 32.35)),
        (67.79568, 8.638, None),
        (-66.20801, 1.2, (1.921189, 23.96)),
        (663.39753, d15, None),  # 15
        (107.04018, 5.8, (1.496997, 81.61)),
        (-94.60917, 0.2, None),
        (114.97574, 4.2, (1.496997, 81.61)),
        (-182.21043, 0.2, None),
        (69.47396, 6.0, (1.487489, 70.44)),  # 20
        (-79.09053, 1.5, (1.903658, 31.32)),
        (192.62875, 20.496, None),
        (INF, 10.0, None),  # 23: stop
        (9683.2518, 4.4, (1.854779, 24.8)),
        (-49.09864, 1.0, (1.65844, 50.84)),  # 25
        (47.84612, d26, None),
        (402.72567, 4.0, (1.71999, 50.27)),
        (-87.36308, 2.024, None),
        (34.01137, 4.4, (1.68893, 31.16)),
        (-127.94458, 1.0, (1.86074, 23.08)),  # 30
        (49.12405, d31, None),
        (94.3948, 2.0, (1.68893, 31.16)),
        (-147.35376, 1.0, (1.83481, 42.73)),
        (42.71705, d34, None),
        (-180.6676, 0.1, (1.56093, 36.64)),  # 35
        (-265.53822, 1.0, (1.816, 46.59)),
        (35.91344, 6.5, (1.64769, 33.72)),
        (-73.75303, d38, None),
        (INF, 1.6, (1.5168, 63.88)),
        (INF, 0.5, None),  # 40
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12591121B2/example-4")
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
    # From surface 38, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[37:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
