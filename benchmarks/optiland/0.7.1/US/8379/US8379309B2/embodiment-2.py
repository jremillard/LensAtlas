"""US8379309B2/embodiment-2: zoom lens, 17 elements, 103 to 290.988 mm, f/4.2 to 5.77. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d24, d30
    1: (103.0004, 4.19521, 5.9176, 31.8494, 6.7064, 13.0704, 14.779, 4.8873, 15.540106),
    2: (173.137, 5.20078, None, 64.2689, 5.4465, 12.8671, 7.3453, 0.9823, 19.314975),
    3: (290.9875, 5.77104, None, 78.0862, 2.343, 12.2986, 1.0405, 0.9769, 39.545717),
}


def rows(d5, d8, d14, d19, d24, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (97.4862, 5.0, (1.497, 81.6)),  # 1
        (INF, 0.2, None),
        (77.3293, 1.3148, (1.66446, 35.9)),
        (45.145, 7.0, (1.497, 81.6)),
        (207.5201, d5, None),  # 5
        (36.712, 0.964, (1.60342, 38)),
        (21.0702, 4.1148, (1.5168, 64.2)),
        (349.9036, d8, None),
        (-64.6153, 0.8, (1.72342, 38)),
        (20.3886, 0.3021, None),  # 10
        (28.4769, 2.3531, (1.94595, 18)),
        (-71.054, 0.9241, (1.90366, 31.3)),
        (26.1168, 5.6018, None),
        (INF, d14, None),  # 14: stop
        (46.6674, 3.6687, (1.497, 81.6)),  # 15
        (-29.8586, 0.2448, None),
        (25.8134, 0.8737, (1.68893, 31.2)),
        (13.2775, 4.8623, (1.497, 81.6)),
        (-126.1962, d19, None),
        (68.0915, 1.0331, (1.85135, 40.1)),  # 20
        (17.5955, 1.1737, None),
        (-68.8514, 3.1757, (1.72825, 28.3)),
        (-9.7544, 0.8, (1.72916, 54.7)),
        (54.3116, d24, None),
        (22.9474, 5.5415, (1.5168, 64.2)),  # 25
        (-18.3046, 2.8424, None),
        (-15.8126, 0.8, (1.91082, 35.2)),
        (-59.0815, 0.2, None),
        (67.131, 1.7241, (1.72342, 38)),
        (1427.7344, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8379309B2/embodiment-2")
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
