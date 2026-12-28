"""US20040042087A1/embodiment-3: zoom lens, 16 elements, 52.468 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 24
EPD = 52.468 / 2.8
HALF_FIELD = 12.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (144.917, 4.5, (1.84666, 23.78)),  # 1
    (106.988, 0.5, None),
    (97.833, 7.88, (1.497, 81.54)),
    (-1064.379, 0.1, None),
    (125.667, 5.9, (1.48749, 70.23)),  # 5
    (227.31, 12.641, None),
    (54.408, 2.88, (1.84666, 23.78)),
    (42.045, 0.441, None),
    (45.198, 7.583, (1.51633, 64.14)),
    (2046.151, 1.08, None),  # 10
    (-655.523, 2.22, (1.883, 40.76)),
    (33.09, 3.303, None),
    (-67.278, 2.0, (1.48749, 70.23)),
    (31.144, 5.55, (1.84666, 23.78)),
    (-261.694, 2.005, None),  # 15
    (-35.593, 2.0, (1.7725, 49.6)),
    (-971.185, 25.398, None),
    (153.448, 4.12, (1.6968, 55.53)),
    (-80.673, 0.123, None),
    (343.299, 2.66, (1.8061, 40.92)),  # 20
    (50.791, 0.5, None),
    (54.806, 6.5, (1.497, 81.54)),
    (-54.806, 1.0, None),
    (INF, 1.29, None),  # 24: stop
    (34.94, 6.32, (1.497, 81.54)),  # 25
    (-179.799, 0.928, None),
    (-68.958, 2.62, (1.64769, 33.79)),
    (121.068, 28.111, None),
    (141.931, 5.01, (1.6516, 58.55)),
    (-49.033, 11.765, None),  # 30
    (-28.987, 1.88, (1.83481, 42.72)),
    (-53.512, 30.91, None),
    (INF, 4.0, (1.51633, 64.14)),
    (INF, 1.0, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle):
    lens = Optic("US20040042087A1/embodiment-3")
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


lens = build(HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
