"""US9995918B2/data-1: zoom lens, 14 elements, 56.8 to 241.2 mm, f/4.16 to 5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d21, d25, d27
    1: (56.8, 4.16, 13.52, 5.84, 28.83, 13.99, 4.1, 14.03, 39.68),
    2: (133.96, 5.18, 5.82, 41.3, 12.68, 7.61, 4.18, 13.96, 62.21),
    3: (241.2, 5.88, 3.24, 60.84, 1.5, 9.94, 3.15, 14.98, 71.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.82409e-08, -3.20726e-10, -4.69114e-13, -7.02763e-16, -1.00869e-19),
    4: (0.0, 9.77507e-07, 3.68942e-10, -3.61221e-13, -7.63401e-16, -1.96184e-18),
}  # fmt: skip


def rows(d4, d9, d15, d21, d25, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (48.239, 7.29, (1.497, 81.5)),  # 1
        (-285.954, 0.2, None),
        (83.279, 3.0, (1.58306, 30.2)),
        (47.535, d4, None),
        (-426.758, 1.0, (1.72458, 50.2)),  # 5
        (17.993, 2.72, (1.80809, 22.8)),
        (36.522, 2.63, None),
        (-31.345, 0.8, (1.804, 46.6)),
        (-79.092, d9, None),
        (-301.698, 2.62, (1.804, 46.6)),  # 10
        (-44.143, 0.1, None),
        (29.827, 5.21, (1.497, 81.5)),
        (-48.378, 1.4, (1.91665, 34.2)),
        (275.908, 6.31, None),
        (INF, d15, None),  # 15: stop
        (-102.909, 1.0, (1.85433, 32.5)),
        (40.604, 0.31, None),
        (57.001, 3.27, (1.72916, 54.7)),
        (-48.598, 0.73, None),
        (32.333, 3.42, (1.65844, 50.9)),  # 20
        (-589.109, d21, None),
        (-93.36, 1.55, (1.76182, 26.5)),
        (-38.443, 2.0, None),
        (-39.528, 1.0, (1.68437, 56.6)),
        (32.062, d25, None),  # 25
        (132.749, 1.97, (1.54072, 47.2)),
        (-204.915, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9995918B2/data-1")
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
