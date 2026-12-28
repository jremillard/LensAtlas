"""US9979892B2/example-4: zoom lens, 28 elements, 9.94 to 114.74 mm, f/1.84 to 1.89. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 33

POSITIONS = {  # focal length, F-number, half field, d20, d29, d32, d40, d50
    1: (9.94, 1.84, 38.83, 1.3, 112.55, 12.25, 44.83, 7.6),
    2: (50.77, 1.81, 8.95, 89.63, 12.41, 13.6, 50.92, 11.95),
    3: (114.74, 1.89, 3.99, 111.72, 2.81, 1.58, 48.94, 13.44),
}


def rows(d20, d29, d32, d40, d50):
    """Surfaces 1 to 53: radius, thickness, (index, Abbe number)."""
    return [
        (352.242, 3.8, (1.6968, 55.5)),  # 1
        (104.041, 24.36, None),
        (637.609, 3.3, (1.6968, 55.5)),
        (241.306, 21.69, None),
        (-270.969, 3.2, (1.6968, 55.5)),  # 5
        (424.805, 0.2, None),
        (220.267, 14.95, (1.72825, 28.5)),
        (-1297.462, 2.34, None),
        (-2221.241, 13.08, (1.43387, 95.1)),
        (-199.457, 0.1, None),  # 10
        (-3132.723, 21.5, (1.48749, 70.2)),
        (-122.985, 3.6, (1.68893, 31.1)),
        (-248.191, 9.69, None),
        (185.08, 3.8, (1.72342, 38)),
        (97.997, 22.25, (1.497, 81.6)),  # 15
        (929.628, 0.2, None),
        (187.599, 19.28, (1.43387, 95.1)),
        (-271.215, 0.2, None),
        (121.483, 8.92, (1.5924, 68.3)),
        (247.406, d20, None),  # 20
        (63.329, 1.5, (1.816, 46.6)),
        (35.592, 9.44, None),
        (-90.312, 1.4, (1.816, 46.6)),
        (46.868, 8.03, None),
        (-87.428, 9.82, (1.6134, 44.3)),  # 25
        (-25.142, 1.4, (1.618, 63.4)),
        (872.297, 0.2, None),
        (105.329, 6.82, (1.64769, 33.8)),
        (-83.603, d29, None),
        (-47.573, 1.7, (1.788, 47.4)),  # 30
        (125.887, 3.54, (1.84666, 23.9)),
        (-209.511, d32, None),
        (INF, 1.5, None),  # 33: stop
        (-596.974, 5.46, (1.66672, 48.3)),
        (-58.235, 0.2, None),  # 35
        (133.032, 5.19, (1.48749, 70.2)),
        (-136.84, 2.49, None),
        (-69.613, 4.4, (1.61405, 55)),
        (-48.95, 1.8, (1.804, 46.6)),
        (-109.606, d40, None),  # 40
        (265.255, 7.53, (1.497, 81.5)),
        (-87.563, 0.2, None),
        (-356.11, 2.0, (1.834, 37.2)),
        (56.431, 11.07, (1.497, 81.5)),
        (-151.517, 2.1, None),  # 45
        (232.953, 7.82, (1.52249, 59.8)),
        (-87.749, 1.8, (1.801, 35)),
        (-223.497, 0.2, None),
        (56.707, 8.88, (1.497, 81.5)),
        (-768.316, d50, None),  # 50
        (INF, 50.0, (1.6968, 55.5)),
        (INF, 19.0, (1.51633, 64.2)),
        (INF, 12.34, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9979892B2/example-4")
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
