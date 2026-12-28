"""US8085478B2/embodiment-2: zoom lens, 7 elements, 4.42 to 20.85 mm, f/2.88 to 6.05. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.42, 2.88, 37.0, 13.34, 3.28, 4.17),
    2: (7.64, 3.98, 26.88, 6.39, 7.07, 4.12),
    3: (20.85, 6.05, 10.53, 0.35, 22.4, 3.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-68.5575, 3.78622e-05, 2.0236e-06, -4.70081e-08, 2.52815e-10),
    2: (-2.49393, 1.44227e-03, -1.94554e-05, 6.60863e-07, -1.17492e-08),
    5: (-0.251823, -2.88572e-04, -6.45912e-06, 2.41205e-07, -1.45631e-08),
    13: (-866.414, 4.57251e-04, -3.29303e-05, 1.21213e-06, -1.8308e-08),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 14: radius, thickness, (index, Abbe number)."""
    return [
        (-80.129, 1.05, (1.84954, 40.1)),  # 1
        (5.455, 1.84, None),
        (9.481, 1.7, (1.92286, 18.9)),
        (20.781, d4, None),
        (5.694, 1.56, (1.84954, 40.1)),  # 5
        (72.752, 0.2, None),
        (7.145, 1.1, (1.6968, 55.5)),
        (-39.682, 0.4, (1.80518, 25.4)),
        (3.743, 0.82, None),
        (55.891, 0.9, (1.6968, 55.5)),  # 10
        (-17.093, 0.5, None),
        (INF, d12, None),  # 12: stop
        (53.691, 1.7, (1.6935, 53.2)),
        (-19.657, d14, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085478B2/embodiment-2")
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
