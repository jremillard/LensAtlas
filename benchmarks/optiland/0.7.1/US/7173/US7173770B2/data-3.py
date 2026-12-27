"""US7173770B2/data-3: zoom lens, 6 elements, 24.83 to 100.01 mm, f/5.58 to 12.91. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d5, d11, d13
    1: (24.83, 5.58, 28.94, 1.53, 2.25, 12.51, 6.679556),
    2: (49.88, 8.46, None, 4.51, 3.44, 6.96, 27.154534),
    3: (100.01, 12.91, None, 10.62, 4.22, 3.5, 60.87053),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, -7.8546e-05, 9.9824e-07, 2.4247e-08, -1.4068e-10),
    11: (0.0, 7.5903e-05, 5.8299e-07, -1.5682e-08, 3.0052e-10),
    12: (0.0, 7.0522e-05, 5.484e-07, -4.5184e-09, 2.3416e-11),
}  # fmt: skip


def rows(d4, d5, d11, d13):
    """Surfaces 1 to 13: radius, thickness, (index, Abbe number)."""
    return [
        (-21.256, 1.0, (1.68893, 31.07)),  # 1
        (-50.557, 0.2, None),
        (21.8, 2.46, (1.48749, 70.23)),
        (-33.759, d4, None),
        (INF, d5, None),  # 5: stop
        (-9.679, 1.0, (1.72916, 54.68)),
        (-95.617, 0.2, None),
        (46.686, 3.0, (1.51742, 52.43)),
        (-17.418, 0.2, None),
        (116.948, 3.5, (1.58913, 61.28)),  # 10
        (-10.916, d11, None),
        (-13.337, 1.5, (1.7432, 49.34)),
        (114.203, d13, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7173770B2/data-3")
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
