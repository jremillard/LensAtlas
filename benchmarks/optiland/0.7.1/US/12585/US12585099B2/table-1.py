"""Microscope objective, 12 elements, 4.01 mm, f/0.909. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 10
EPD = 4.41144

ROWS = [  # radius, thickness, index
    (INF, -44.73, None),  # 1
    (-25.439, 1.04, 1.755),
    (4.81, 0.0, None),
    (4.81, 2.72, 1.9229),
    (6.69, 19.5, None),  # 5
    (49.28, 8.22, 1.5691),
    (-17.21, 0.0, None),
    (-17.21, 1.0, 1.713),
    (28.9, 12.25, None),
    (INF, -12.25, None),  # 10: stop
    (28.9, 12.25, 1.5503),
    (-20.08, 0.29, None),
    (73.26, 8.47, 1.437),
    (-27.716, 0.0, None),
    (-27.716, 1.0, 1.7433),  # 15
    (28.9, 0.0, None),
    (28.9, 6.92, 1.437),
    (-39.7, 0.18, None),
    (32.52, 8.54, 1.4378),
    (-27.716, 0.0, None),  # 20
    (-27.716, 1.46, 1.8348),
    (-86.27, 0.72, None),
    (32.52, 4.93, 1.5928),
    (389.22, 0.2, None),
    (18.189, 5.83, 1.6921),  # 25
    (49.28, 15.303, None),  # 26
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12585099B2/table-1")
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
lens = build(ROWS, angle=3.435)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
