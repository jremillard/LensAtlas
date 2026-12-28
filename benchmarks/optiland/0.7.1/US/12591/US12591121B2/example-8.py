"""US12591121B2/example-8: zoom lens, 24 elements, 206 to 679 mm, f/5.6 to 7.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, half field, d7, d15, d26, d31, d34, d38, d40
    1: (206.0, 5.6, 5.87, 29.369, 73.022, 4.115, 2.5, 21.782, 6.656, 60.545),
    2: (349.178, 5.667, 3.45, 54.807, 45.442, 5.698, 2.5, 25.652, 3.524, 60.366),
    3: (679.0, 7.7, 1.79, 61.392, 1.0, 4.2, 8.85, 61.893, 0.2, 60.455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    35: (0.0, 6.23272e-07, 4.5742e-10, -8.07994e-13, 1.79217e-15),
}  # fmt: skip


def rows(d7, d15, d26, d31, d34, d38, d40):
    """Surfaces 1 to 42: radius, thickness, (index, Abbe number)."""
    return [
        (199.65699, 5.5, (1.48749, 70.32)),  # 1
        (870.00053, 0.2, None),
        (120.33194, 10.0, (1.496997, 81.61)),
        (27574.902, 22.0, None),
        (134.38217, 7.1, (1.496997, 81.61)),  # 5
        (-720.08206, 2.0, (1.806099, 33.27)),
        (157.03441, d7, None),
        (228.93734, 6.0, (1.84666, 23.8)),
        (-114.21937, 1.5, (1.603, 65.44)),
        (55.94416, 1.524, None),  # 10
        (65.30486, 4.8, (1.80809, 22.74)),
        (-205.54332, 1.2, (1.85026, 32.35)),
        (68.92805, 10.429, None),
        (-64.80801, 1.2, (1.921189, 23.96)),
        (1483.1468, d15, None),  # 15
        (104.99405, 5.8, (1.496997, 81.61)),
        (-89.8211, 0.2, None),
        (123.52811, 4.2, (1.496997, 81.61)),
        (-189.13537, 0.2, None),
        (72.70242, 6.0, (1.487489, 70.44)),  # 20
        (-73.20487, 1.5, (1.903658, 31.32)),
        (192.86458, 19.855, None),
        (INF, 10.0, None),  # 23: stop
        (-7500.2055, 4.4, (1.854779, 24.8)),
        (-47.26357, 1.0, (1.65844, 50.84)),  # 25
        (50.22911, d26, None),
        (682.82542, 4.0, (1.71999, 50.27)),
        (-84.11431, 1.802, None),
        (34.65118, 4.4, (1.68893, 31.16)),
        (-115.99702, 1.0, (1.86074, 23.08)),  # 30
        (52.01736, d31, None),
        (76.97765, 2.0, (1.68893, 31.16)),
        (-461.73538, 1.0, (1.83481, 42.73)),
        (42.19461, d34, None),
        (-201.45277, 0.1, (1.56093, 36.64)),  # 35
        (-313.00355, 1.0, (1.816, 46.59)),
        (43.36113, 6.5, (1.64769, 33.72)),
        (-66.78891, d38, None),
        (INF, 1.5, (1.5168, 63.88)),
        (150.0, d40, None),  # 40
        (INF, 1.6, (1.5168, 63.88)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12591121B2/example-8")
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
    # From surface 40, the last one with power.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(thickness for _, thickness, _ in table[39:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
