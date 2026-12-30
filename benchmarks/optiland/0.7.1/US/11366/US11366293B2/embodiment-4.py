"""Wide-angle lens, 4 elements, 1.213 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.551364

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-99.0, 1.5206, -5.8205, 37.849, -187.08, 589.82, -993.61, 647.97),
    3: (6.8804, 1.7396, -30.387, 1050.5, -24167.0, 313840.0, -2128800.0, 5685000.0),
    5: (-5.0214, 0.27039, 4.7739, -104.47, 1320.0, -8593.4, 26701.0, -31125.0),
    6: (-50.552, -3.1638, 11.461, -41.827, 99.336, -131.83, 70.136, 4.8319),
    7: (-5.0783, 0.14547, -0.90154, 3.1679, -10.983, 20.843, -19.362, 6.5493),
    8: (-1.1647, 1.4656, -4.2493, 10.986, -28.006, 46.586, -40.902, 14.441),
    9: (-1.9989, -1.144, 10.354, -34.991, 65.362, -72.206, 43.969, -11.201),
    10: (-3.7566, -1.3033, 6.897, -12.87, 12.6, -6.8766, 1.9494, -0.21767),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.37, None),  # 1
    (2.961, 0.268, 1.6153),
    (0.991, 0.102, None),
    (INF, 0.038, None),  # 4: stop
    (6.861, 0.956, 1.5444),  # 5
    (1.114, 0.068, None),
    (0.443, 0.82, 1.5444),
    (-0.737, 0.237, None),
    (-0.338, 0.337, 1.67),
    (-0.571, 0.381, None),  # 10
    (INF, 0.21, 1.5168),
    (INF, 0.177, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11366293B2/embodiment-4")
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=51.4)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
