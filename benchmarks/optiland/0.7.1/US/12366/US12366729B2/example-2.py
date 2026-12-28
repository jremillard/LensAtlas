"""US12366729B2/example-2: telephoto lens, 18 elements, 390 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 20
EPD = 390 / 2.9
HALF_FIELD = 3.15645

ROWS = [  # radius, thickness, (index, Abbe number)
    (488.1215, 8.7, (1.5186, 69.89)),  # 1
    (-1041.4766, 0.1, None),
    (198.3557, 11.0, (1.433852, 95.25)),
    (748.0721, 95.6214, None),
    (139.4073, 11.5, (1.433852, 95.25)),  # 5
    (-398.2673, 0.1, None),
    (-416.7878, 3.0, (1.68376, 37.64)),
    (193.0312, 59.3389, None),
    (151.2115, 7.0, (1.66382, 27.35)),
    (-207.8119, 0.1, None),  # 10
    (-213.0278, 1.8, (1.749504, 35.33)),
    (53.8659, 8.5, (1.49782, 82.57)),
    (461.5207, 22.9652, None),
    (73.7387, 6.2, (1.618, 63.34)),
    (-4051.4628, 4.1, None),  # 15
    (59.7259, 4.4, (1.71736, 29.57)),
    (90.4676, 0.9409, None),
    (157.9242, 1.8, (1.90265, 35.77)),
    (42.9276, 6.1064, None),
    (INF, 7.3677, None),  # 20: stop
    (-167.1137, 1.8, (1.910822, 35.25)),
    (128.227, 3.2883, None),
    (-87.1091, 4.1, (1.846663, 23.78)),
    (-40.4123, 1.8, (1.49782, 82.57)),
    (196.586, 4.6, None),  # 25
    (79.1062, 3.8, (1.654115, 39.68)),
    (892.4512, 37.2721, None),
    (62.0976, 5.5, (1.6968, 55.52)),
    (-569.2364, 10.0, None),
    (INF, 1.5, (1.5168, 63.88)),  # 30
    (INF, 0.1, None),
    (71.5905, 1.5, (1.804, 46.6)),
    (30.4774, 8.8, (1.61266, 44.46)),
    (-122.5264, 5.1181, None),
    (-66.8928, 1.5, (2.000694, 25.46)),  # 35
    (201.582, 53.9996, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366729B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
