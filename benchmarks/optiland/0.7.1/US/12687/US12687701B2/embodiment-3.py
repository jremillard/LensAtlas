"""Wide-angle lens, 7 elements, 7.003 mm, f/1.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 4.24424

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (2.1903, 0.0063257, -0.00098208, 0.00010373, -6.4862e-06, 2.0725e-07, -1.8694e-09, -3.3106e-11),
    3: (-1.4695, 0.006588, -0.00068562, -2.3205e-05, 2.0334e-05, -2.7899e-06, 1.689e-07, -3.947e-09),
    13: (-9.3975, 0.0012339, -8.3264e-05, 4.7342e-06, -2.5647e-07, 7.717e-09, -1.2496e-10, 1.0693e-12),
    14: (-3.0514, 0.0018348, -1.9236e-05, -3.5781e-06, 1.9387e-07, -6.0264e-09, 1.1212e-10, -8.2573e-13),
    15: (-1.7056, -0.0067283, 0.00061334, -3.8976e-05, 1.5488e-06, -4.128e-08, 6.7862e-10, -5.3004e-12),
    16: (-3.2312, -0.0051016, 0.00048689, -3.3914e-05, 1.3876e-06, -3.5274e-08, 5.2358e-10, -3.6088e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -5.238, None),  # 1
    (-12.177, 0.459, 1.7738),
    (12.175, 2.139, None),
    (-5.734, 3.283, 1.497),
    (-7.091, -0.643, None),  # 5
    (INF, 0.693, None),  # 6: stop
    (12.423, 2.303, 1.6131),
    (-24.747, 4.5, None),
    (8.445, 7.477, 1.497),
    (-7.0, 0.0, None),  # 10
    (-7.0, 0.36, 1.7283),
    (19.0, 0.056, None),
    (11.24, 3.921, 1.5831),
    (-10.524, 0.8, None),
    (4.084, 0.655, 1.8514),  # 15
    (3.309, 2.754, None),
    (INF, 0.9, 1.5168),
    (INF, 0.949, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12687701B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
radius, thickness, index = ROWS[1]
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)], first=2))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)], first=4))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)], first=13))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)], first=15))
lens = build(ROWS, angle=49.44)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
