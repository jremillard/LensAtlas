"""Miniature camera lens, 7 elements, 6.52 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 3
EPD = 5.2228

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.7071, -0.00040254, -0.00047246, -1.9121e-05, -3.6981e-05, 1.722e-05, -6.5871e-06, 1.3285e-06, -1.2081e-07, 4.0707e-09),
    2: (-94.8666, 0.0072873, -0.00801, 0.0034393, -0.0011583, 0.00029065, -5.0244e-05, 5.5885e-06, -3.5549e-07, 9.7817e-09),
    4: (-99.0, 0.012805, -0.0086229, 0.0054836, -0.002103, 0.0005573, -0.00010113, 1.1832e-05, -8.0195e-07, 2.3621e-08),
    5: (-0.0432, 0.0046124, -0.0026842, 0.0031349, -0.001252, 0.00036428, -8.2096e-05, 1.2867e-05, -1.2333e-06, 5.2505e-08),
    6: (-11.523, 5.7012e-05, -0.0024453, -0.00095551, 0.0012377, -0.00034562, 2.7629e-05, 5.1687e-06, -1.2736e-06, 7.7641e-08),
    7: (99.0, -0.014991, -0.0079517, 0.012674, -0.006378, 0.0017436, -0.00027133, 2.166e-05, -5.9011e-07, -9.4747e-09),
    8: (12.0723, 0.0017289, -0.013776, 0.016671, -0.0081326, 0.0020277, -0.00025741, 1.3224e-05, 0.0, 0.0),
    9: (-93.8847, 0.014392, -0.017012, 0.0078276, -0.0025798, 0.00061528, -8.5913e-05, 5.0267e-06, 0.0, 0.0),
    10: (-4.283, -0.021239, 0.01304, -0.0072417, 0.0025143, -0.00026943, -4.2354e-05, 7.7965e-06, 0.0, 0.0),
    11: (0.1969, -0.065187, 0.032314, -0.020589, 0.009366, -0.0031485, 0.00073947, -0.00010242, 0.0, 0.0),
    12: (99.0, -0.02306, 0.0018657, -0.0039003, 0.0017544, -0.00060861, 7.3564e-05, 0.0, 0.0, 0.0),
    13: (66.9131, -0.027728, 0.0091047, -0.0086677, 0.0063857, -0.0035864, 0.001253, -0.00024212, 2.0357e-05, 0.0),
    14: (74.8487, -0.0879, 0.026286, -0.009407, 0.0044789, -0.0018044, 0.00039525, -3.1655e-05, 0.0, 0.0),
    15: (-24.2393, -0.03967, 0.0064306, -0.00044362, -0.0002528, 7.555e-05, -8.9728e-06, 4.3216e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (3.4337, 1.1965, 1.55),  # 1
    (12.1739, 0.3702, None),
    (INF, -0.1862, None),
    (-400.0, 0.45, 1.67),
    (10.53, 0.2479, None),  # 5
    (4.3314, 0.8281, 1.55),
    (54.7964, 0.025, None),
    (9.4158, 0.7862, 1.55),
    (-24.1899, 0.025, None),
    (3.2391, 0.38, 1.67),  # 10
    (1.8956, 0.9747, None),
    (33.0269, 0.6739, 1.67),
    (-15.5428, 0.5836, None),
    (-17.9339, 0.75, 1.55),
    (4.2903, 0.1501, None),  # 15
    (INF, 0.21, 1.52),
    (INF, 0.5351, None),  # 17
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12287461B2/table-11")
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
lens = build(ROWS, angle=22.9)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
