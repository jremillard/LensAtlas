"""US9001256B2/embodiment-3: zoom lens, 30 elements, 10 to 660 mm, f/1.8 to 3.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 40

POSITIONS = {  # focal length, F-number, half field, d18, d27, d39
    1: (10.0, 1.8, 28.81, 2.01, 245.65, 3.5),
    2: (70.0, 1.79, 4.49, 118.64, 105.11, 27.41),
    3: (660.0, 3.3, 0.48, 159.55, 3.29, 88.32),
}


def rows(d18, d27, d39):
    """Surfaces 1 to 59: radius, thickness, (index, Abbe number)."""
    return [
        (-1394.396, 5.5, (1.834, 37.2)),  # 1
        (741.975, 2.0, None),
        (623.943, 16.56, (1.80518, 25.4)),
        (-5276.11, 5.0, None),
        (-1180.51, 5.5, (1.72916, 54.7)),  # 5
        (2806.585, 2.0, None),
        (1085.396, 18.19, (1.5924, 68.3)),
        (-744.172, 0.2, None),
        (450.462, 4.5, (2.0033, 28.3)),
        (229.891, 0.02, None),  # 10
        (225.838, 29.66, (1.43387, 95.1)),
        (-2381.667, 49.59, None),
        (263.045, 20.18, (1.43387, 95.1)),
        (1880.174, 0.2, None),
        (222.504, 19.01, (1.43387, 95.1)),  # 15
        (772.583, 0.2, None),
        (230.849, 14.99, (1.497, 81.5)),
        (543.412, d18, None),
        (268.944, 2.0, (1.816, 46.6)),
        (58.663, 6.78, None),  # 20
        (-167.962, 1.9, (1.755, 52.3)),
        (124.304, 5.43, None),
        (-87.283, 1.9, (1.816, 46.6)),
        (73.008, 10.05, (1.92286, 21.3)),
        (-79.581, 1.09, None),  # 25
        (-75.798, 2.2, (1.883, 40.8)),
        (295.867, d27, None),
        (300.546, 10.26, (1.5924, 68.3)),
        (-129.39, 0.2, None),
        (213.995, 10.66, (1.48749, 70.2)),  # 30
        (-157.026, 3.04, None),
        (-99.893, 2.5, (1.72047, 34.7)),
        (-126.735, 0.2, None),
        (118.088, 2.5, (1.84666, 23.9)),
        (62.493, 0.12, None),  # 35
        (61.014, 14.1, (1.497, 81.5)),
        (-6767.69, 0.2, None),
        (127.098, 6.95, (1.48749, 70.2)),
        (-9031.175, d39, None),
        (INF, 4.5, None),  # 40: stop
        (-76.206, 1.8, (1.816, 46.6)),
        (57.329, 0.2, None),
        (37.532, 5.7, (1.80809, 22.8)),
        (143.612, 4.97, None),
        (-56.408, 2.0, (1.883, 40.8)),  # 45
        (91.618, 30.04, (1.80518, 25.4)),
        (-451.779, 5.5, None),
        (-778.121, 6.39, (1.62041, 60.3)),
        (-82.192, 0.2, None),
        (-385.987, 2.1, (1.834, 37.2)),  # 50
        (52.98, 8.31, (1.62041, 60.3)),
        (-48.784, 0.2, None),
        (228.661, 8.78, (1.48749, 70.2)),
        (-38.133, 2.1, (1.834, 37.2)),
        (-104.874, 0.2, None),  # 55
        (82.711, 6.22, (1.62041, 60.3)),
        (-1012.775, 2.0, None),
        (INF, 55.5, (1.51633, 64.2)),
        (INF, 9.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9001256B2/embodiment-3")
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
