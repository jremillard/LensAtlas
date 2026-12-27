"""US12809138B2/example-6: zoom lens, 10 elements, 14.47 to 28.47 mm, f/4.1 to 6.22. Optiland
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

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17
    1: (14.47, 4.1, 43.35, 15.12, 1.64, 1.83),
    2: (19.96, 5.01, None, 7.96, 0.67, 9.96),
    3: (28.47, 6.22, None, 0.79, 4.33, 13.47),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -1.05255e-04, 6.96967e-07, -3.2046e-09),
    4: (0.0, -1.71621e-04, 6.71606e-07, -5.21171e-09),
    16: (0.0, 2.57526e-04, 2.11426e-06, -6.79744e-08),
    17: (0.0, 2.59203e-04, 1.45831e-06, -4.89468e-08),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (93.086, 1.0, (1.7725, 49.6)),  # 1
        (11.534, 5.04, None),
        (35.096, 2.5, (1.5311, 55.9)),
        (18.745, 1.76, None),
        (34.034, 2.4, (1.84666, 23.8)),  # 5
        (247.52, d6, None),
        (21.135, 3.07, (1.7725, 49.6)),
        (-83.384, 2.42, None),
        (INF, 1.42, None),  # 9: stop
        (11.906, 1.79, (1.60311, 60.6)),  # 10
        (24.109, 0.36, None),
        (-32.365, 1.05, (1.72151, 29.2)),
        (11.247, 0.46, None),
        (18.005, 2.74, (1.60311, 60.6)),
        (-16.851, d15, None),  # 15
        (-20.785, 2.0, (1.5311, 55.9)),
        (-46.785, d17, None),
        (227.811, 1.0, (1.65844, 50.9)),
        (39.504, 5.98, None),
        (41.856, 6.15, (1.72916, 54.7)),  # 20
        (-63.192, 13.08, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US12809138B2/example-6")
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
