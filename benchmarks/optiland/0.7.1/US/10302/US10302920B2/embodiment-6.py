"""Camera lens for visible and infrared light, 6 elements, 4.633 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 1.93042

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.0001981357, -1.340481e-06, 2.87798e-09, 0.0),
    2: (0.0, 0.0002761147, -6.527141e-06, 6.215075e-07, 0.0),
    4: (0.0, -0.002060557, -5.808618e-05, -1.898289e-05, 0.0),
    5: (0.0, -0.002885247, 0.0001238428, -7.844835e-06, 0.0),
    6: (0.0, -0.003808936, 0.0001507847, -1.544533e-06, 0.0),
    7: (0.0, -0.001473213, 3.64265e-05, -1.156921e-06, 0.0),
    8: (0.0, -0.0007430699, 3.759547e-05, -1.738054e-06, 0.0),
    9: (0.0, 0.0001146367, 3.20673e-05, 3.291454e-07, 0.0),
    10: (0.0, 0.0001844509, 1.923476e-05, -7.007774e-07, 0.0),
    11: (0.0, -0.001371738, 3.985607e-05, -1.359166e-07, 0.0),
    12: (0.0, -0.0008251547, 5.645082e-05, -1.685789e-07, 0.0),
    13: (0.0, -0.0004585916, -2.543423e-05, 9.692976e-07, -9.32047e-09),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (76.22024782, 2.094, 1.569),  # 1
    (5.493555726, 11.498, None),
    (INF, 0.2, None),
    (233.7424655, 3.249, 1.904),
    (-6.930187522, 0.819, None),  # 5
    (-25.60651117, 2.0, 2.002),
    (11.67403806, 0.019, None),
    (13.10878197, 4.442, 1.517),
    (-6.045001257, 0.208, None),
    (11.107377, 5.728, 1.517),  # 10
    (-10.53708859, 0.407, None),
    (-7.187644648, 2.006, 2.002),
    (39.985766, 0.331, None),
    (INF, 1.192, 1.517),
    (INF, 0.808, None),  # 15
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US10302920B2/embodiment-6")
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
lens = build(ROWS, angle=70.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
