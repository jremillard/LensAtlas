"""US9746651B2/example-1: zoom lens, 18 elements, 1 to 25.104 mm, f/1.6 to 4.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d8, d16, d19, d27, d29
    1: (1.0002, 1.60057, 35.6445, 0.1475, 4.0379, 1.6697, 0.451, 0.3479),
    2: (5.011, 3.70212, 5.0883, 2.7058, 1.4796, 0.7046, 0.9723, 0.7918),
    3: (25.1039, 4.40042, 1.0181, 4.1008, 0.0847, 0.1694, 0.3294, 1.9698),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -2.28711e-02, 1.75042e-02, -1.73984e-03),
    12: (0.0, -2.06913e-02, 1.53652e-02, 2.59599e-03),
    17: (0.0, -9.36753e-03, -4.09252e-04, -8.60255e-04),
    20: (0.0, -2.09059e-02, -8.57122e-03, -8.30917e-03),
    21: (0.0, 4.83182e-03, -3.20287e-02, 1.5685e-02),
    26: (0.0, -6.5761e-02, -9.55406e-02, 6.36764e-02),
}  # fmt: skip


def rows(d8, d16, d19, d27, d29):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (8.3115, 0.2373, (1.80518, 25.5)),  # 1
        (5.7415, 0.0017, (1.56732, 42.8)),
        (5.7415, 1.0542, (1.437, 95.1)),
        (48.191, 0.0339, None),
        (6.5616, 0.6235, (1.437, 95.1)),  # 5
        (24.1258, 0.0339, None),
        (5.1804, 0.6665, (1.59282, 68.6)),
        (15.7023, d8, None),
        (39.2347, 0.1186, (2.001, 29.1)),
        (2.1825, 0.5041, None),  # 10
        (-6.2748, 0.1017, (1.88202, 37.2)),
        (2.6555, 0.0169, None),
        (2.0798, 0.6431, (1.95906, 17.5)),
        (-5.4304, 0.0017, (1.56732, 42.8)),
        (-5.4304, 0.0847, (1.91082, 35.2)),  # 15
        (2.312, d16, None),
        (2.1582, 0.3699, (1.59201, 67)),
        (5.3756, 0.2947, None),
        (INF, d19, None),  # 19: stop
        (1.4262, 0.798, (1.55332, 71.7)),  # 20
        (-61.4683, 0.0339, None),
        (6.5307, 0.0973, (2.001, 29.1)),
        (1.8886, 0.0017, (1.56732, 42.8)),
        (1.8886, 0.5009, (1.497, 81.6)),
        (-10.7905, 0.035, None),  # 25
        (3.3602, 0.1739, (1.58699, 59.5)),
        (INF, d27, None),
        (-5.5272, 0.0847, (2.001, 29.1)),
        (2.089, d29, None),
        (23.3807, 0.2335, (2.00272, 19.3)),  # 30
        (-3.477, 0.1695, None),
        (INF, 0.2542, (1.5168, 64.2)),
        (INF, 0.6764, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9746651B2/example-1")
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
