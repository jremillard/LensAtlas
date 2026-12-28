"""US12572001B2/embodiment-6: zoom lens, 12 elements, 15.6 to 29.15 mm, f/4.54 to 5.73. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d23
    1: (15.6, 4.54, 49.09, 30.79, 2.82, 10.38, 18.33),
    2: (19.0, 4.86, 44.98, 19.62, 2.53, 8.6, 24.39),
    3: (29.15, 5.73, 35.72, 1.2, 3.93, 7.1, 34.47),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 8.69555e-06, -1.43147e-07, 1.23812e-09, -8.16964e-12),
    21: (0.0, 4.80363e-05, -4.52567e-08, 1.32395e-09, -7.4026e-12),
}  # fmt: skip


def rows(d8, d17, d19, d23):
    """Surfaces 1 to 23: radius, thickness, (index, Abbe number)."""
    return [
        (46.382, 1.8, (2.0509, 26.9)),  # 1
        (19.375, 6.91, None),
        (148.313, 1.4, (1.95375, 32.3)),
        (28.489, 5.81, None),
        (-43.395, 1.3, (1.497, 81.5)),  # 5
        (35.729, 0.2, None),
        (35.165, 8.11, (1.79522, 32)),
        (-51.64, d8, None),
        (100.0, 1.0, (1.51753, 52.4)),
        (20.0, 2.47, (1.82588, 45)),  # 10
        (-7234.968, 3.06, None),
        (INF, 7.94, None),  # 12: stop
        (20.503, 3.02, (1.56724, 64.1)),
        (-21.985, 0.74, None),
        (-16.908, 1.0, (1.90043, 37.4)),  # 15
        (58.603, 4.42, (1.497, 81.5)),
        (-15.011, d17, None),
        (-23.876, 1.1, (1.85, 35)),
        (-82.849, d19, None),
        (112.899, 3.87, (1.49967, 65.6)),  # 20
        (-32.833, 2.02, None),
        (-40.113, 1.5, (1.75377, 52.3)),
        (-87.118, d23, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12572001B2/embodiment-6")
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
