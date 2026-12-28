"""US8179609B2/embodiment-13: zoom lens, 23 elements, 10.5 to 388.15 mm, f/2 to 3.67. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d10, d18, d21, d28, d45
    1: (10.5, 2.0, 27.65, 1.19, 132.74, 11.13, 17.52, 10.001991),
    2: (63.13, 2.0, 4.98, 92.71, 20.96, 23.55, 25.37, 10.001141),
    3: (388.15, 3.67, 0.81, 128.7, 7.58, 1.41, 24.89, 10.047738),
}


def rows(d10, d18, d21, d28, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (2652.061, 3.0, (1.8061, 40.9)),  # 1
        (204.831, 1.05, None),
        (197.497, 15.28, (1.43387, 95.1)),
        (-271.18, 1.25, None),
        (208.026, 10.98, (1.43387, 95.1)),  # 5
        (-761.727, 0.2, None),
        (131.175, 8.25, (1.43387, 95.1)),
        (313.243, 0.2, None),
        (102.231, 4.95, (1.43387, 95.1)),
        (131.368, d10, None),  # 10
        (192.381, 1.5, (1.883, 40.8)),
        (21.509, 9.38, None),
        (-49.445, 1.5, (1.816, 46.6)),
        (-305.945, 0.7, None),
        (39.516, 6.67, (1.80809, 22.8)),  # 15
        (-435.042, 0.41, None),
        (248.9, 1.5, (1.816, 46.6)),
        (60.878, d18, None),
        (-51.193, 1.3, (1.717, 47.9)),
        (51.947, 2.99, (1.84649, 23.9)),  # 20
        (344.246, d21, None),
        (322.535, 5.17, (1.60738, 56.8)),
        (-71.155, 0.15, None),
        (59.01, 7.81, (1.51823, 58.9)),
        (-79.696, 0.35, None),  # 25
        (46.164, 9.05, (1.48749, 70.2)),
        (-51.986, 1.5, (1.834, 37.2)),
        (72.123, d28, None),
        (INF, 2.0, None),  # 29: stop
        (133.53, 4.73, (1.48749, 70.2)),  # 30
        (-55.172, 1.5, (1.883, 40.8)),
        (126.627, 42.46, None),
        (-302.336, 5.0, (1.51742, 52.4)),
        (-38.361, 0.15, None),
        (537.796, 1.5, (1.7725, 49.6)),  # 35
        (110.0, 4.92, (1.51742, 52.4)),
        (-98.222, 0.4, None),
        (71.291, 7.55, (1.51742, 52.4)),
        (-34.196, 1.5, (1.883, 40.8)),
        (174.577, 0.14, None),  # 40
        (28.85, 5.44, (1.48749, 70.2)),
        (95.804, 3.8, None),
        (INF, 33.0, (1.60859, 46.4)),
        (INF, 13.2, (1.5168, 64.2)),
        (INF, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8179609B2/embodiment-13")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
