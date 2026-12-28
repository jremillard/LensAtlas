"""US11435564B2/embodiment-5: zoom lens, 24 elements, 18.6 to 34 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 28

POSITIONS = {  # focal length, F-number, half field, d16, d24, d27, d30
    1: (18.6, 2.9, 49.31, 1.0, 17.33, 0.59, 21.34),
    2: (25.0, 2.9, 40.87, 18.73, 4.65, 4.92, 11.96),
    3: (34.0, 2.9, 32.47, 34.49, 2.0, 1.3, 2.47),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.60605e-06, -2.43862e-09, 1.65832e-12, -6.46105e-16, 2.41181e-19, -9.69561e-23, 1.48551e-26),
    8: (0.0, 5.88112e-07, -1.21534e-09, -1.57029e-12, 1.79328e-15, -9.42142e-19, 0.0, 0.0),
    29: (0.0, -3.69192e-06, -4.3576e-10, 2.71966e-13, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d16, d24, d27, d30):
    """Surfaces 1 to 43: radius, thickness, (index, Abbe number)."""
    return [
        (140.862, 2.4, (1.76385, 48.5)),  # 1
        (25.512, 18.09, None),
        (-90.338, 1.65, (1.76385, 48.5)),
        (43.377, 5.26, None),
        (65.759, 7.63, (1.85478, 24.8)),  # 5
        (-328.127, 1.5, None),
        (503.309, 6.73, (1.53775, 74.7)),
        (-74.589, 4.33, None),
        (-161.818, 1.5, (1.8, 29.8)),
        (47.169, 11.1, (1.497, 81.5)),  # 10
        (-217.018, 0.27, None),
        (82.098, 2.0, (1.834, 37.2)),
        (36.107, 12.3, (1.58913, 61.1)),
        (-662.386, 0.2, None),
        (99.199, 10.33, (1.76385, 48.5)),  # 15
        (-77.444, d16, None),
        (108.594, 1.1, (1.83481, 42.7)),
        (27.864, 4.01, None),
        (-122.364, 1.0, (1.497, 81.5)),
        (73.758, 0.2, None),  # 20
        (38.321, 3.41, (2.001, 29.1)),
        (1409.012, 2.66, None),
        (-65.791, 1.0, (1.76385, 48.5)),
        (95.286, d24, None),
        (-351.921, 1.0, (1.8919, 37.1)),  # 25
        (219.982, 1.27, (1.71736, 29.5)),
        (880.637, d27, None),
        (INF, 1.83, None),  # 28: stop
        (47.118, 3.62, (1.6968, 55.5)),
        (-388.017, d30, None),  # 30
        (122.584, 4.9, (1.76385, 48.5)),
        (-82.436, 11.27, None),
        (58.602, 6.74, (1.51742, 52.4)),
        (-41.831, 1.2, (2.00069, 25.5)),
        (42.11, 0.2, None),  # 35
        (27.618, 8.87, (1.59522, 67.7)),
        (-50.372, 0.54, None),
        (-274.585, 1.2, (2.00069, 25.5)),
        (21.399, 8.69, (1.92286, 18.9)),
        (-88.829, 2.0, None),  # 40
        (-139.461, 7.29, (1.497, 81.5)),
        (-16.982, 1.1, (2.0033, 28.3)),
        (-72.131, 29.39, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11435564B2/embodiment-5")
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
