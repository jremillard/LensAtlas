"""US8208205B2/embodiment-3: zoom lens, 5 elements, 6.45 to 18.38 mm, f/3.29 to 5.6. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (6.45, 3.29, 31.03, 12.93, 8.23, 0.998697),
    2: (12.42, 4.43, 17.35, 3.51, 12.39, 0.99578),
    3: (18.38, 5.6, 11.92, 0.2, 16.54, 1.010903),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.69839, 2.32329e-04, 7.87516e-07, 5.28903e-08, -3.49647e-10),
    5: (-0.0164111, 2.67855e-04, 5.6799e-05, -1.13576e-06, 5.81917e-07),
    6: (0.0, 2.23721e-03, 0.0, 0.0, 0.0),
    8: (-0.166762, 1.14342e-03, 1.63248e-04, -1.56668e-05, 5.16928e-06),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 12: radius, thickness, (index, Abbe number)."""
    return [
        (-98.995, 0.7, (1.90366, 31.3)),  # 1
        (7.02, 1.51, None),
        (10.93, 1.4, (2.14352, 17.8)),
        (22.217, d4, None),
        (4.891, 1.8, (1.8061, 40.4)),  # 5: stop
        (-10.415, 0.06, None),
        (-16.162, 1.0, (1.83917, 23.9)),
        (5.97, 0.75, None),
        (-6.129, 0.7, (1.48749, 70.2)),
        (-4.268, d10, None),  # 10
        (INF, 1.94, (1.51633, 64.1)),
        (INF, d12, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8208205B2/embodiment-3")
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
