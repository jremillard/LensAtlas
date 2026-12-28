"""US8085478B2/embodiment-5: zoom lens, 6 elements, 4.55 to 21.07 mm, f/2.88 to 7.78. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (4.55, 2.88, 36.88, 13.64, 4.91, 3.6),
    2: (13.23, 5.46, 16.32, 2.46, 14.48, 3.58),
    3: (21.07, 7.78, 10.42, 0.29, 23.08, 3.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-552.558, 1.17613e-04, 1.69941e-06, -6.1842e-08, 4.01512e-10, 0.0),
    2: (-1.68185, 1.17631e-03, -1.82191e-05, 9.43969e-07, -1.81545e-08, 0.0),
    5: (-1.08494, 1.06827e-03, 1.19765e-05, 7.99367e-07, -3.06143e-09, 1e-08),
    8: (12.3124, 4.58023e-09, 4.58023e-11, 4.58023e-13, 4.58023e-15, 0.0),
    9: (15.6985, 5.15497e-04, -4.33305e-05, 6.72224e-13, 6.72224e-15, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-51.347, 1.05, (1.84954, 40.1)),  # 1
        (6.285, 1.61, None),
        (9.383, 1.9, (2.2, 17)),
        (14.794, d4, None),
        (4.321, 1.7, (2, 40)),  # 5
        (26.092, 0.5, (1.80809, 22.8)),
        (3.296, 0.6, None),
        (13.224, 1.3, (1.7725, 49.6)),
        (-22.061, 0.5, None),
        (INF, d10, None),  # 10: stop
        (17.492, 1.42, (1.6968, 55.5)),
        (-66.105, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8085478B2/embodiment-5")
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
