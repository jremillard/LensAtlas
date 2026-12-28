"""US7177094B2/example-12: zoom lens, 9 elements, 3.257 to 9.747 mm, f/2.52 to 4.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16
    1: (3.25717, 2.5244, 32.7, 9.37157, 1.10006, 3.67578),
    2: (5.63806, 3.3633, 19.4, 4.85881, 8.11201, 1.18818),
    3: (9.74723, 4.2965, 11.3, 0.89899, 1.30017, 11.94819),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -7.636e-05, -3.2706e-05, 4.2217e-07),
    10: (0.0, -9.5407e-04, -1.7864e-05, -3.9103e-06),
    19: (0.0, 2.5017e-05, 5.7463e-04, -6.4941e-05),
}  # fmt: skip


def rows(d8, d14, d16):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (11.6487, 0.7, (1.7725, 49.6)),  # 1
        (4.881, 1.55, None),
        (INF, 6.8, (1.7725, 49.6)),
        (INF, 0.15, None),
        (-170.6138, 0.7, (1.7725, 49.6)),  # 5
        (6.6934, 0.5, None),
        (6.6793, 1.25, (1.84666, 23.78)),
        (13.3262, d8, None),
        (INF, 0.0, None),  # 9: stop
        (3.9559, 1.8, (1.7432, 49.34)),  # 10
        (9.5, 0.7, (1.84666, 23.78)),
        (3.5668, 0.5, None),
        (7.5793, 1.65, (1.72916, 54.68)),
        (-14.4945, d14, None),
        (9.1093, 1.0, (1.48749, 70.23)),  # 15
        (13.6404, d16, None),
        (146.0359, 0.7, (1.84666, 23.78)),
        (9.0, 1.45, (1.7432, 49.34)),
        (-22.2698, 0.7, None),
        (INF, 0.6, (1.51633, 64.14)),  # 20
        (INF, 1.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US7177094B2/example-12")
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
