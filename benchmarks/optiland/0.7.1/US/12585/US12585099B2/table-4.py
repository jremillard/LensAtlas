"""Microscope objective, 12 elements, 4.739 mm, f/1.075. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 4.40837

ROWS = [  # radius, thickness, index
    (INF, -45.156, None),  # 1
    (-30.946, 1.067, 1.755),
    (4.705, 0.0, None),
    (4.705, 2.406, 1.9229),
    (6.768, 19.319, None),  # 5
    (47.658, 9.624, 1.5691),
    (-18.522, 0.0, None),
    (-18.522, 1.086, 1.713),
    (27.158, 11.654, None),
    (INF, -11.654, None),  # 10: stop
    (27.158, 11.654, 1.5503),
    (-19.809, 5.848, None),
    (76.128, 6.699, 1.437),
    (-21.59, 0.0, None),
    (-21.59, 1.369, 1.7433),  # 15
    (48.985, 0.0, None),
    (48.985, 7.632, 1.437),
    (-30.604, 0.775, None),
    (63.412, 6.721, 1.4378),
    (-33.408, 0.0, None),  # 20
    (-33.408, 8.877, 1.8348),
    (-93.891, 1.558, None),
    (24.326, 6.609, 1.5928),
    (154.697, 0.997, None),
    (17.438, 5.953, 1.6921),  # 25
    (23.251, 15.5, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12585099B2/table-4")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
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
out["f_element1"] = focal_length(build([(radius, thickness, index), (ROWS[2][0], 0.0, None)]))
radius, thickness, index = ROWS[3]
out["f_element2"] = focal_length(build([(radius, thickness, index), (ROWS[4][0], 0.0, None)]))
radius, thickness, index = ROWS[5]
out["f_element3"] = focal_length(build([(radius, thickness, index), (ROWS[6][0], 0.0, None)]))
radius, thickness, index = ROWS[7]
out["f_element4"] = focal_length(build([(radius, thickness, index), (ROWS[8][0], 0.0, None)]))
radius, thickness, index = ROWS[10]
out["f_element5"] = focal_length(build([(radius, thickness, index), (ROWS[11][0], 0.0, None)]))
radius, thickness, index = ROWS[12]
out["f_element6"] = focal_length(build([(radius, thickness, index), (ROWS[13][0], 0.0, None)]))
radius, thickness, index = ROWS[14]
out["f_element7"] = focal_length(build([(radius, thickness, index), (ROWS[15][0], 0.0, None)]))
radius, thickness, index = ROWS[16]
out["f_element8"] = focal_length(build([(radius, thickness, index), (ROWS[17][0], 0.0, None)]))
radius, thickness, index = ROWS[18]
out["f_element9"] = focal_length(build([(radius, thickness, index), (ROWS[19][0], 0.0, None)]))
radius, thickness, index = ROWS[20]
out["f_element10"] = focal_length(build([(radius, thickness, index), (ROWS[21][0], 0.0, None)]))
radius, thickness, index = ROWS[22]
out["f_element11"] = focal_length(build([(radius, thickness, index), (ROWS[23][0], 0.0, None)]))
radius, thickness, index = ROWS[24]
out["f_element12"] = focal_length(build([(radius, thickness, index), (ROWS[25][0], 0.0, None)]))
lens = build(ROWS, angle=3.69)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
