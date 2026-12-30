"""Wide-angle lens, 17 elements, 17.2 mm, f/4.02. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 19
EPD = 4.27861

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (-1.03337, -3.0161e-06, -1.75946e-10, 2.83614e-12, -2.07198e-14),
    32: (0.0, 1.378e-05, 1.89914e-08, -3.65199e-12, 3.56919e-14),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (55.4116, 4.5, 1.78472),  # 1
    (34.9965, 8.63, None),
    (46.3673, 4.0, 1.74949),
    (26.2458, 10.13, None),
    (44.517, 3.5, 1.58312),  # 5
    (16.1517, 10.09, None),
    (109.1269, 9.12, 1.65411),
    (-35.806, 2.8, 1.497),
    (22.495, 6.88, None),
    (24.0261, 6.99, 1.65411),  # 10
    (-37.837, 1.8, 1.60311),
    (14.9686, 1.88, None),
    (23.1685, 4.84, 1.62588),
    (-56.8406, 0.63, None),
    (-28.8248, 1.2, 1.834),  # 15
    (1501.6599, 0.2, None),
    (33.932, 3.77, 1.51742),
    (-24.8489, 2.88, None),
    (INF, 2.07, None),
    (-50.9991, 1.0, 1.834),  # 20
    (33.8538, 0.15, None),
    (17.6293, 2.91, 1.5927),
    (-92.1092, 0.2, None),
    (35.1209, 1.0, 1.834),
    (11.0695, 5.79, 1.497),  # 25
    (-25.4903, 4.43, None),
    (-14.9581, 1.2, 1.834),
    (-119.6868, 0.15, None),
    (145.0957, 8.92, 1.497),
    (-17.5215, 0.15, None),  # 30
    (-56.4604, 5.0, 1.58312),
    (-27.6583, 50.092946, None),  # 32
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US7589905B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
lens = build(ROWS, angle=62.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
