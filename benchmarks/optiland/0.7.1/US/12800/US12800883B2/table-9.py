"""Wide-angle lens, 7 elements, 4.906 mm, f/2.04. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 6
EPD = 2.4049

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    4: (-1.6311, -0.0022866, -0.017002, 0.015775, -0.0066816, 0.00081778, 0.00036166, -0.00015709, 2.3333e-05, -1.2549e-06, 0.0),
    5: (121.76, -0.0053236, -0.0036771, 0.0067016, -0.0058538, 0.0029835, -0.00091188, 0.00016444, -1.6121e-05, 6.6229e-07, 0.0),
    15: (66.028, -0.00063592, -0.0085887, 0.0054286, -0.0021621, 0.00054055, -8.4622e-05, 8.0058e-06, -4.1679e-07, 9.154e-09, 0.0),
    16: (11.005, -0.0053457, 0.00020403, -0.0001293, 5.232e-05, -1.2281e-05, 1.8139e-06, -1.6992e-07, 9.7276e-09, -3.0881e-10, 4.1537e-12),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, -5.373, None),  # 1
    (-55.699, 2.001, 1.5891),
    (2.851, 1.734, None),
    (-8.145, 0.953, 1.81),
    (-55.727, 0.685, None),  # 5
    (INF, -0.131, None),  # 6: stop
    (10.68, 1.386, 1.7725),
    (-8.445, 0.487, None),
    (21.903, 1.599, 1.5891),
    (-10.083, 0.271, None),  # 10
    (6.785, 2.823, 1.5928),
    (-3.603, 0.0, None),
    (-3.603, 0.691, 1.7847),
    (29.222, 1.515, None),
    (-76.806, 2.936, 1.5891),  # 15
    (-19.73, 0.225, None),
    (INF, 0.7, 1.5168),
    (INF, 2.416, None),  # 18
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US12800883B2/table-9")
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
lens = build(ROWS, angle=64.6)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
