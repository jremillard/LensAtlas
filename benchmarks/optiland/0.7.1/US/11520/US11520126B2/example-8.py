"""US11520126B2/example-8: zoom lens, 17 elements, 34.178 to 51.689 mm, f/2.43 to 2.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 6000.0
STOP = 17

POSITIONS = {  # focal length, F-number, d4, d12, d25, d35, d41
    1: (34.1777, 2.43344, 2.0, 44.7561, 2.0, 16.5, 1.006184),
    2: (41.9805, 2.48036, 16.1671, 23.3636, 7.9383, 17.787, 1.012107),
    3: (51.6888, 2.54896, 27.1616, 2.0, 16.8347, 19.2597, 1.019063),
}


def rows(d4, d12, d25, d35, d41):
    """Surfaces 1 to 41: radius, thickness, (index, Abbe number)."""
    return [
        (180.3927, 3.5, (1.80518, 25.5)),  # 1
        (71.63, 3.8401, None),
        (73.6164, 18.3529, (1.8042, 46.5)),
        (8284.9266, d4, None),
        (102.8959, 2.8, (1.62041, 60.3)),  # 5
        (49.0951, 12.2959, None),
        (-339.6406, 2.2, (1.497, 81.6)),
        (40.8917, 12.0255, None),
        (-168.1452, 2.2, (1.497, 81.6)),
        (128.4197, 0.2, None),  # 10
        (60.1374, 9.763, (1.53172, 48.8)),
        (-254.6451, d12, None),
        (-415.1044, 2.0, (1.5168, 64.2)),
        (66.3265, 19.5454, None),
        (144.2842, 4.2262, (1.738, 32.3)),  # 15
        (-209.9808, 34.8663, None),
        (INF, 35.0287, None),  # 17: stop
        (-40.1474, 2.0, (1.5168, 64.2)),
        (-82.4282, 0.2, None),
        (-2628.3776, 6.9315, (1.4586, 90.2)),  # 20
        (-47.1517, 16.6913, None),
        (689.2207, 6.2337, (1.4586, 90.2)),
        (-73.855, 2.0252, None),
        (-54.4701, 2.2, (1.62041, 60.3)),
        (-80.0906, d25, None),  # 25
        (123.1954, 5.8604, (1.4586, 90.2)),
        (-257.4431, 0.9777, None),
        (-187.8606, 2.2, (1.56732, 42.8)),
        (65.3898, 3.9935, None),
        (188.9371, 6.829, (1.4586, 90.2)),  # 30
        (-110.4581, 3.8133, None),
        (-56.2538, 2.2, (1.57501, 41.5)),
        (-91.8194, 0.2, None),
        (116.3077, 11.5441, (1.4586, 90.2)),
        (-75.2963, d35, None),  # 35
        (INF, 91.0, (1.5168, 64.2)),
        (INF, 1.0, None),
        (INF, 1.0, (1.47401, 65.4)),
        (INF, 1.0, None),
        (INF, 3.0, (1.50847, 61.2)),  # 40
        (INF, d41, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US11520126B2/example-8")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number))
print(json.dumps(out))
