"""US11143852B2/embodiment-9: zoom lens, 13 elements, 17.5 to 27.5 mm, f/2.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d25
    1: (17.5, 2.9001, 52.4786, 16.9527, 1.5, 5.7254, 13.6467),
    2: (22.0, 2.9001, None, 8.2625, 1.9253, 6.1609, 16.8485),
    3: (27.5, 2.9001, None, 1.2, 2.5717, 6.1329, 20.736),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (2.3554, 5.63471e-05, -3.26682e-07, 1.00072e-09, -1.17701e-12, -1.88438e-15),
    4: (0.1008, 5.42937e-05, -3.06529e-07, -3.63644e-10, 8.32643e-12, -3.46288e-14),
    9: (0.0, -9.28259e-06, -1.77863e-08, 1.08966e-10, -3.75312e-13, 0.0),
    24: (0.0, -2.38929e-04, 1.22551e-06, -8.20489e-09, 4.12193e-11, -1.28092e-13),
    25: (0.0, -1.94636e-04, 1.35828e-06, -7.50619e-09, 3.21968e-11, -6.85586e-14),
}  # fmt: skip


def rows(d8, d17, d19, d25):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.0, 1.8, (1.72916, 54.67)),  # 1
        (17.6846, 3.4244, None),
        (32.7014, 1.7, (1.6935, 53.18)),
        (16.4714, 9.7187, None),
        (-39.4214, 1.0, (1.497, 81.61)),  # 5
        (70.1772, 0.15, None),
        (35.7604, 5.4096, (1.62004, 36.26)),
        (-72.8884, d8, None),
        (40.9225, 0.8, (1.861, 37.1)),
        (17.9883, 4.3722, (1.61772, 49.81)),  # 10
        (-123.5638, 7.9809, None),
        (INF, 1.0, None),  # 12: stop
        (24.897, 4.7951, (1.53775, 74.7)),
        (-64.3209, 0.15, None),
        (23.9008, 0.8, (1.883, 40.8)),  # 15
        (11.4921, 6.8076, (1.497, 81.61)),
        (-40.4592, d17, None),
        (351.1231, 0.7, (1.48749, 70.24)),
        (15.963, d19, None),
        (32.6679, 5.8277, (1.51823, 58.9)),  # 20
        (-16.2745, 0.15, None),
        (-21.5991, 0.8, (1.734, 51.47)),
        (157.9588, 2.8368, None),
        (-56.5696, 1.3, (1.88202, 37.22)),
        (-223.9375, d25, None),  # 25
        (INF, 2.5, (1.5168, 64.2)),
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US11143852B2/embodiment-9")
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
