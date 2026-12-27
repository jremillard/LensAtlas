"""US8542446B2/embodiment-5: zoom lens, 12 elements, 4.65 to 64.999 mm, f/3.58 to 6.28. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d6, d12, d19, d21, d23
    1: (4.65, 3.58003, 40.7265, 0.305, 19.0154, 5.3359, 3.0445, 0.904619),
    2: (17.4002, 5.47052, None, 13.1596, 5.8493, 5.8777, 9.5789, 0.890414),
    3: (64.9995, 6.27507, None, 25.0706, 1.3032, 14.8307, 4.2257, 0.840267),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, -7.18404e-04, -2.38605e-05, -8.2273e-07, 0.0),
    20: (0.0, -1.44429e-04, 3.93254e-06, 3.07661e-07, -1.38658e-08),
    21: (0.0, -1.01717e-04, 2.1363e-06, 4.46802e-07, -1.80129e-08),
}  # fmt: skip


def rows(d6, d12, d19, d21, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (47.8276, 0.75, (1.84666, 23.8)),  # 1
        (28.213, 0.01, (1.56732, 42.8)),
        (28.213, 3.277, (1.497, 81.6)),
        (-1107.8748, 0.15, None),
        (25.2966, 2.383, (1.72916, 54.7)),  # 5
        (77.8517, d6, None),
        (64.5421, 0.3, (1.883, 40.8)),
        (5.7281, 2.9078, None),
        (-28.8918, 0.3, (1.7859, 43.9)),
        (16.4955, 0.4155, None),  # 10
        (11.4171, 1.415, (1.94595, 18)),
        (54.3402, d12, None),
        (6.0373, 3.3296, (1.497, 81.6)),
        (-48.6335, 0.9326, None),
        (12.1769, 3.2418, (1.8047, 41)),  # 15
        (-40.5576, 0.01, (1.56732, 42.8)),
        (-40.5576, 0.4, (1.84666, 23.8)),
        (7.3379, 0.3, None),
        (INF, d19, None),  # 19: stop
        (10.7096, 1.7945, (1.525, 70.3)),  # 20
        (682.8765, d21, None),
        (INF, 0.78, (1.5168, 64.2)),
        (INF, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8542446B2/embodiment-5")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
