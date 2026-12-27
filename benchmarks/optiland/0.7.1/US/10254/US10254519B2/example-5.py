"""US10254519B2/example-5: zoom lens, 17 elements, 110.01 to 165.27 mm, f/3.85 to 5.79. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d20, d26, d30
    1: (110.01, 3.85, 11.36, 30.204, 16.382, 38.527645),
    2: (165.27, 5.79, None, 2.79, 2.997, 79.336366),
}


def rows(d20, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (INF, 4.383, (1.67, 57.35)),  # 1
        (-120.3492, 0.2, None),
        (123.8392, 8.775, (1.603, 65.44)),
        (-57.5144, 1.0, (1.80518, 25.45)),
        (-2068.4328, 0.2, None),  # 5
        (59.4372, 5.265, (1.744, 44.81)),
        (346.5097, 3.227, None),
        (-73.6296, 1.0, (1.618, 63.34)),
        (58.0987, 2.119, None),
        (803.3224, 4.248, (1.84666, 23.78)),  # 10
        (-56.0849, 0.254, None),
        (-117.3915, 1.0, (1.804, 46.6)),
        (71.0633, 25.519, None),
        (206.0658, 6.366, (1.603, 65.44)),
        (-22.2088, 2.54, (1.85026, 32.35)),  # 15
        (-33.7361, 1.0, None),
        (INF, 3.484, None),  # 17: stop
        (-38.6007, 3.316, (1.84666, 23.78)),
        (-23.0383, 1.0, (1.65844, 50.84)),
        (77.7892, d20, None),  # 20
        (70.166, 7.673, (1.59319, 67.9)),
        (-27.8116, 1.0, (1.62588, 35.72)),
        (-118.2774, 2.629, None),
        (89.1486, 10.125, (1.65844, 50.84)),
        (-41.4146, 1.0, (1.834, 37.18)),  # 25
        (-199.0265, d26, None),
        (29563.44, 5.025, (1.80518, 25.45)),
        (-60.0038, 3.335, None),
        (-49.7969, 1.0, (1.72342, 38.03)),
        (56.339, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10254519B2/example-5")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
