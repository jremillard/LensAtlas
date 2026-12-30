"""Wide-angle lens, 4 elements, 1.209 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 4
EPD = 0.589756

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (329.71, 1.9178, -8.4887, 65.423, -511.23, 3280.4, -14104.0, 36713.0, -51693.0, 30059.0),
    3: (5.8712, 3.5456, -47.637, 1444.3, -31037.0, 450990.0, -4174300.0, 23263000.0, -70486000.0, 88943000.0),
    5: (-4.6678, 0.11475, 0.37821, -276.44, 7544.1, -101200.0, 803900.0, -3949000.0, 11305000.0, -14431000.0),
    6: (199.41, -4.7264, 32.884, -229.0, 1237.0, -4736.9, 12082.0, -19740.0, 18840.0, -7544.3),
    7: (-18.017, -0.23246, -1.0199, 14.055, -66.64, 214.06, -500.27, 663.28, -431.42, 146.07),
    8: (-0.33852, 1.9899, -17.99, 110.3, -427.98, 1169.0, -2269.4, 2884.2, -2117.1, 695.1),
    9: (-21.326, -0.026402, -26.822, 214.52, -989.51, 2995.7, -6062.0, 7854.0, -5808.0, 1842.4),
    10: (-1.1037, -4.2477, 15.783, -48.141, 113.6, -198.71, 245.3, -199.79, 95.575, -20.19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -0.567, None),  # 1
    (13.294, 0.209, 1.6153),
    (1.905, 0.358, None),
    (INF, 0.054, None),  # 4: stop
    (2.605, 0.614, 1.5346),  # 5
    (36690810.0, 0.049, None),
    (0.876, 0.509, 1.5346),
    (-0.868, 0.05, None),
    (1.147, 0.25, 1.67),
    (0.458, 0.23, None),  # 10
    (INF, 0.61, 1.5168),
    (INF, 0.098, None),  # 12
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US11467373B2/embodiment-3")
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
lens = build(ROWS, angle=50.5)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
