"""US9678317B2/embodiment-1: zoom lens, 25 elements, 45 to 810 mm, f/4.5 to 6.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d12, d21, d24, d45
    1: (45.0, 4.5, 18.21, 10.0, 135.9, 1.0, 54.986084),
    2: (360.0, 4.5, 2.35, 116.76, 9.26, 20.87, 55.063881),
    3: (810.0, 6.83, 1.05, 133.26, 10.5, 3.14, 55.025722),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (973498.0, 2.31247e-06, 4.19291e-10, -5.17688e-12, -6.8705e-14, 8.08198e-16, -2.95438e-18, -3.78802e-21),
    26: (-1.02447, 8.56896e-07, 4.82804e-10, -1.11536e-12, 3.74032e-15, -2.44824e-18, -5.57191e-21, 7.94532e-24),
}  # fmt: skip


def rows(d12, d21, d24, d45):
    """Surfaces 1 to 45: radius, thickness, (index, Abbe number)."""
    return [
        (171.566, 17.3, (1.48749, 70.2)),  # 1
        (-2020.966, 1.0, None),
        (160.873, 3.4, (1.72916, 54.7)),
        (103.41, 5.64, None),
        (116.704, 22.15, (1.43387, 95.1)),  # 5
        (-335.843, 1.5, None),
        (-267.352, 3.2, (1.72916, 54.7)),
        (214.311, 15.52, None),
        (151.203, 17.14, (1.43387, 95.1)),
        (-319.974, 0.2, None),  # 10
        (137.411, 6.49, (1.43387, 95.1)),
        (204.597, d12, None),
        (-16816.966, 1.2, (1.7725, 49.6)),
        (29.929, 7.11, None),
        (-104.154, 1.0, (1.618, 63.3)),  # 15
        (30.718, 7.91, (1.72047, 34.7)),
        (-67.474, 3.62, None),
        (-34.029, 1.0, (1.618, 63.3)),
        (450.776, 0.2, None),
        (93.693, 2.63, (1.54814, 45.8)),  # 20
        (-6580.233, d21, None),
        (-68.94, 1.0, (1.72916, 54.7)),
        (166.734, 3.39, (1.84666, 23.8)),
        (-941.897, d24, None),
        (109.548, 6.39, (1.59349, 67)),  # 25
        (-84.491, 1.0, None),
        (47.765, 9.81, (1.618, 63.3)),
        (-118.118, 6.92, None),
        (INF, 2.0, None),  # 29: stop
        (647.61, 6.06, (1.43875, 94.9)),  # 30
        (-36.685, 1.2, (2.0033, 28.3)),
        (776.497, 4.99, None),
        (97.392, 7.65, (1.56732, 42.8)),
        (-43.937, 3.12, None),
        (-89.504, 1.2, (2.001, 29.1)),  # 35
        (17.948, 7.35, (1.84666, 23.8)),
        (104.985, 50.0, None),
        (46.809, 7.83, (1.48749, 70.2)),
        (-43.713, 3.0, None),
        (-88.859, 1.0, (1.83431, 42.7)),  # 40
        (46.519, 6.34, (1.72825, 28.5)),
        (-96.27, 2.84, None),
        (-31.3, 1.0, (1.883, 40.8)),
        (-100.302, 4.54, (1.64769, 33.8)),
        (-48.713, d45, None),  # 45
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9678317B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
