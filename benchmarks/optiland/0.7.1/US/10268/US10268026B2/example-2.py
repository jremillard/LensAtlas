"""US10268026B2/example-2: zoom lens, 9 elements, 1 to 1.022 mm, f/2.05 to 2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8

POSITIONS = {  # focal length, F-number, half field, object distance, d7, d16, d18
    1: (1.0, 2.0506, 38.624, INF, 0.5707, 0.2796, 0.6777),
    2: (0.9837, 2.0506, None, 27.086, 0.5707, 0.1939, 0.7634),
    3: (1.0222, 2.23, None, 5.407, 0.4133, 0.1622, 0.9525),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.2541, -3.1095e-02, -3.1108e-01, 7.8697e-01, -2.7179e+00),
    16: (0.0, 3.8533e-01, 6.7573e-01, 1.5412e-01, 2.8386e+00),
}  # fmt: skip


def rows(d7, d16, d18):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (2.1683, 0.0865, (1.6516, 58.57)),  # 1
        (0.6037, 0.4696, None),
        (-1.7338, 0.0703, (1.6516, 58.57)),
        (-2.5052, 0.0054, None),
        (2.5066, 0.1196, (1.91082, 35.25)),  # 5
        (-51.3167, 0.2432, None),
        (INF, d7, None),
        (INF, 0.0054, None),  # 8: stop
        (0.9353, 0.2267, (1.49782, 82.57)),
        (-2.6799, 0.03, None),  # 10
        (1.3064, 0.1581, (1.816, 46.59)),
        (-2.7803, 0.0541, (1.6398, 34.55)),
        (0.9475, 0.2049, None),
        (-1.1175, 0.1622, (1.74077, 27.74)),
        (3.0862, 0.1173, (1.85135, 40.1)),  # 15
        (-1.9644, d16, None),
        (3.4543, 0.1301, (1.618, 63.34)),
        (-8.5882, d18, None),
        (INF, 0.0859, (1.5168, 64.2)),
        (INF, 0.0541, None),  # 20
        (INF, 0.0378, (1.5168, 64.2)),
        (INF, 0.0378, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle, distance=INF):
    lens = Optic("US10268026B2/example-2")
    lens.surfaces.add(index=0, thickness=distance)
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


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, distance, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0, distance=distance)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # The half field is the angle of the chief ray. The same ray is traced with the object at
    # infinity. A close object point would be placed with the paraxial entrance pupil, and its
    # chief ray has another angle.
    if angle:
        out[f"ih_{position}"] = chief_ray_height(build(table, focal / f_number, angle))
print(json.dumps(out))
