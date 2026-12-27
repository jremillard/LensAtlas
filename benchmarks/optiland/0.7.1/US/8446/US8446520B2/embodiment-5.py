"""US8446520B2/embodiment-5: zoom lens, 8 elements, 5.275 to 12.37 mm, f/2.07 to 2.9. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d4, d7, d13, d15, d17
    1: (5.2746, 2.072, 45.4615, 20.6391, 4.4541, 4.6411, 3.659, 0.893823),
    2: (8.0479, 2.42052, None, 9.1232, 4.1301, 6.4485, 4.8944, 0.886768),
    3: (12.3696, 2.90092, None, 1.5, 3.0, 8.688, 7.415, 0.872715),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.833929, 6.02474e-05, 5.1432e-07, -3.69741e-09, 2.97017e-11, 0.0),
    5: (2.55396, -2.77018e-04, -8.654e-06, 1.94516e-07, -1.20753e-08, 0.0),
    9: (0.102267, -2.26353e-04, 5.3552e-06, -5.40727e-07, 1.65403e-08, 0.0),
    15: (0.0, 5.39823e-05, 8.65875e-06, -1.14875e-06, 6.05261e-08, -1.19039e-09),
}  # fmt: skip


def rows(d4, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (180.0, 1.85, (1.68966, 53)),  # 1
        (7.057, 4.404, None),
        (13.752, 2.2, (1.92286, 20.9)),
        (19.696, d4, None),
        (10.853, 2.003, (1.8047, 41)),  # 5
        (125.0, 0.5, (1.7552, 27.5)),
        (13.135, d7, None),
        (INF, 0.3, None),  # 8: stop
        (10.63, 2.524, (1.68863, 52.8)),
        (-51.086, 0.628, None),  # 10
        (12.32, 1.447, (1.83481, 42.7)),
        (-22.327, 0.4, (1.72825, 28.3)),
        (6.306, d13, None),
        (12.843, 2.4, (1.60602, 57.4)),
        (142.132, d15, None),  # 15
        (INF, 0.9, (1.5168, 64.2)),
        (INF, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8446520B2/embodiment-5")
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
