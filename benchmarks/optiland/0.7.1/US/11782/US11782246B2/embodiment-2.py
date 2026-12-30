"""Wide-angle lens, 5 elements, 1.461 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.632468

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (85.52, 0.7184, -1.145, 2.0132, 0.29183, -14.284, 45.347, -71.633, 59.088, -20.394),
    3: (8.981, 0.89148, 0.055904, -17.858, 195.86, -1206.7, 4747.6, -11570.0, 15933.0, -9533.2),
    5: (-15.887, 0.065739, -4.6859, 152.12, -3342.0, 43932.0, -354900.0, 1716200.0, -4555400.0, 5087000.0),
    6: (0.042281, -0.56635, 0.8807, -13.329, 106.28, -637.77, 2522.3, -6304.5, 8954.9, -5597.0),
    7: (99.0, -0.83497, 0.41365, -10.134, 70.608, -257.93, 456.38, -112.97, -807.08, 852.41),
    8: (-99.0, 0.21849, -2.4456, 8.1502, -20.964, 42.915, -61.133, 54.917, -27.846, 6.0744),
    9: (-54.048, 0.18823, 0.52874, -6.2655, 19.803, -32.95, 32.798, -19.9, 6.8979, -1.0668),
    10: (-0.92963, 0.40644, 0.22184, -3.8301, 13.12, -25.514, 32.071, -25.324, 11.25, -2.1254),
    11: (-5.4234, -0.069927, -0.27108, 0.24143, 0.12793, -0.39487, 0.33483, -0.14823, 0.034898, -0.003447),
    12: (-3.2102, -0.16032, 0.046005, 0.01465, -0.007005, -0.0077099, 0.0068079, -0.0022184, 0.000339, -2.0218e-05),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.781, None),  # 1
    (8.534, 0.227, 1.5444),
    (2.158, 0.554, None),
    (INF, 0.016, None),  # 4: stop
    (2.291, 0.612, 1.5444),  # 5
    (-1.569, 0.338, None),
    (-8.082, 0.347, 1.67),
    (13.256, 0.095, None),
    (-1.593, 0.558, 1.5444),
    (-0.623, 0.02, None),  # 10
    (0.726, 0.319, 1.67),
    (0.43, 0.499, None),
    (INF, 0.21, 1.5168),
    (INF, 0.088, None),  # 14
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11782246B2/embodiment-2")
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
radius, thickness, index = ROWS[4]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[5][0], 0.0, None)], first=5))
radius, thickness, index = ROWS[6]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[7][0], 0.0, None)], first=7))
radius, thickness, index = ROWS[8]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[9][0], 0.0, None)], first=9))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)], first=11))
lens = build(ROWS, angle=51.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
