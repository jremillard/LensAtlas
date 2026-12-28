"""US11520126B2/example-7: zoom lens, 16 elements, 49.544 to 103.7 mm, f/2.5 to 2.55. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 4000.0
STOP = 13

POSITIONS = {  # focal length, F-number, d4, d10, d12, d29, d33, d39
    1: (49.5435, 2.50441, 2.0, 42.5357, 54.1414, 1.1515, 16.5, 1.03768),
    2: (71.7373, 2.5254, 29.4032, 24.3229, 35.0676, 7.9079, 19.6269, 1.041269),
    3: (103.7, 2.55051, 53.7528, 6.0, 16.9428, 18.2924, 21.3405, 1.039606),
}


def rows(d4, d10, d12, d29, d33, d39):
    """Surfaces 1 to 39: radius, thickness, (index, Abbe number)."""
    return [
        (118.9246, 3.6, (1.738, 32.3)),  # 1
        (81.9887, 1.0318, None),
        (81.5876, 17.8058, (1.48749, 70.2)),
        (-466.1882, d4, None),
        (364.2996, 3.0, (1.4586, 90.2)),  # 5
        (51.3932, 11.3739, None),
        (377.6084, 2.3, (1.437, 95.1)),
        (48.0166, 0.2, None),
        (47.5261, 8.2602, (1.83481, 42.7)),
        (96.9242, d10, None),  # 10
        (-64.3019, 2.0, (1.5168, 64.2)),
        (141.4002, d12, None),
        (INF, 12.839, None),  # 13: stop
        (266.5321, 5.5971, (1.437, 95.1)),
        (-83.1436, 2.5868, None),  # 15
        (-46.9683, 2.0, (1.5168, 64.2)),
        (-408.4145, 16.2155, None),
        (1895.4862, 8.6633, (1.55032, 75.5)),
        (-59.8418, 0.2, None),
        (94.6328, 6.5391, (1.5927, 35.4)),  # 20
        (-441.5606, 10.7951, None),
        (-128.4692, 2.0, (1.673, 38.3)),
        (89.3391, 2.0163, None),
        (157.9912, 7.3628, (1.437, 95.1)),
        (-93.4544, 3.0419, None),  # 25
        (-55.7061, 2.2, (1.673, 38.3)),
        (-73.8437, 29.6244, None),
        (140.4187, 10.6901, (1.437, 95.1)),
        (-104.9952, d29, None),
        (71.0923, 2.2, (1.738, 32.3)),  # 30
        (51.6185, 3.5628, None),
        (79.9902, 5.9654, (1.437, 95.1)),
        (512.7269, d33, None),
        (INF, 91.0, (1.5168, 64.2)),
        (INF, 1.0, None),  # 35
        (INF, 1.0, (1.47401, 65.4)),
        (INF, 1.0, None),
        (INF, 3.0, (1.50847, 61.2)),
        (INF, d39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US11520126B2/example-7")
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
