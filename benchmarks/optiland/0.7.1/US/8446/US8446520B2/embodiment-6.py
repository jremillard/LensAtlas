"""US8446520B2/embodiment-6: zoom lens, 10 elements, 5.272 to 12.369 mm, f/2.07 to 2.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d15, d17, d19
    1: (5.2722, 2.07113, 45.5746, 20.6299, 4.5627, 4.371, 3.9394, 0.888911),
    2: (8.0461, 2.41942, None, 9.0961, 4.1342, 6.0841, 5.2238, 0.882933),
    3: (12.3686, 2.90424, None, 1.5, 3.0, 8.1675, 7.7877, 0.868175),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-2.3511, 5.39797e-04, -4.24274e-06, 4.317e-08, -2.06007e-10, 0.0),
    5: (2.25128, -2.69414e-04, -8.36928e-06, 1.70475e-07, -1.06907e-08, 0.0),
    10: (-0.0679889, -2.35469e-04, 7.04263e-06, -6.68534e-07, 2.0097e-08, 0.0),
    17: (0.0, 4.92082e-05, 1.12407e-05, -1.40025e-06, 7.3826e-08, -1.4695e-09),
}  # fmt: skip


def rows(d4, d8, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (180.0, 2.289, (1.68966, 53)),  # 1
        (7.288, 4.711, None),
        (14.171, 2.2, (1.92286, 20.9)),
        (19.491, d4, None),
        (10.518, 1.927, (1.80359, 40.8)),  # 5
        (-51.34, 0.005, (1.56732, 42.8)),
        (-51.34, 0.5, (1.8061, 33.3)),
        (13.356, d8, None),
        (INF, 0.3, None),  # 9: stop
        (10.525, 2.65, (1.68863, 52.8)),  # 10
        (-54.919, 0.419, None),
        (12.872, 1.531, (1.83481, 42.7)),
        (-15.87, 0.005, (1.56732, 42.8)),
        (-15.87, 0.4, (1.72825, 28.3)),
        (6.376, d15, None),  # 15
        (12.874, 2.4, (1.60602, 57.4)),
        (97.674, d17, None),
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-6")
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
