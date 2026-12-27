"""US11906717B2/example-5: zoom lens, 18 elements, 102.5 to 389.998 mm, f/4.1 to 5.87. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d20, d24, d27, d30
    1: (102.5002, 4.09951, 12.0879, 2.0, 41.3982, 10.9761, 2.7867, 26.377, 57.2266, 19.921246),
    2: (199.9999, 5.30329, None, 29.4223, 17.9428, 7.0589, 8.2796, 36.9782, 30.722, 57.704388),
    3: (389.9983, 5.8721, None, 69.1048, 3.1963, 9.5364, 2.0, 59.8054, 2.0, 82.143201),
}


def rows(d5, d10, d16, d20, d24, d27, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (157.0076, 3.0, (1.90043, 37.4)),  # 1
        (85.0062, 8.8159, (1.497, 81.6)),
        (647.6724, 0.2857, None),
        (86.1038, 8.5506, (1.497, 81.6)),
        (9477.8908, d5, None),  # 5
        (-335.0315, 1.4286, (1.48749, 70.4)),
        (70.205, 3.7062, None),
        (-197.3982, 1.4286, (1.48749, 70.4)),
        (49.326, 3.7022, (1.84666, 23.8)),
        (78.6041, d10, None),  # 10
        (INF, 1.4286, None),  # 11: stop
        (208.4736, 4.7479, (1.91082, 35.2)),
        (-92.9987, 0.2143, None),
        (56.1475, 7.001, (1.437, 95.1)),
        (-56.1475, 0.9, (2.001, 29.1)),  # 15
        (-1971.7267, d16, None),
        (-213.2857, 1.4286, (1.74077, 27.8)),
        (200.8601, 9.0, None),
        (185.6155, 3.8862, (1.72916, 54.7)),
        (-73.6911, d20, None),  # 20
        (1658.5461, 3.0, (1.84666, 23.8)),
        (-61.2898, 0.8, (1.72916, 54.7)),
        (134.9363, 0.8, (1.87071, 40.7)),
        (43.9931, d24, None),
        (80.3665, 5.0, (1.48749, 70.4)),  # 25
        (-38.9489, 1.1429, (1.84666, 23.8)),
        (-53.8172, d27, None),
        (-79.3084, 3.2959, (1.85883, 30)),
        (-39.8188, 1.2, (1.72916, 54.7)),
        (224.6487, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11906717B2/example-5")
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
