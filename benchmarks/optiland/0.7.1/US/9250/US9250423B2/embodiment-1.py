"""US9250423B2/embodiment-1: zoom lens, 12 elements, 45.4 to 144.001 mm, f/4.16 to 5.72. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18, d20
    1: (45.4003, 4.16055, 13.4581, 6.2201, 17.425, 1.5276, 17.847, 0.45),
    2: (80.8558, 5.26971, 7.5469, 20.5205, 7.4271, 4.2263, 17.6411, 7.955),
    3: (144.0007, 5.72474, 4.2736, 43.6127, 0.7122, 1.7229, 22.1275, 12.6869),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.26572e-05, 6.4475e-10, -3.30806e-10, 2.05826e-12),
    16: (0.0, 1.34361e-05, -2.3166e-07, 8.10613e-09, -9.04381e-11),
}  # fmt: skip


def rows(d3, d8, d16, d18, d20):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (50.919, 1.1, (1.8061, 33.3)),  # 1
        (33.6128, 4.2328, (1.5168, 64.2)),
        (-270.564, d3, None),
        (-154.1576, 0.7, (1.8061, 33.3)),
        (16.1505, 2.2324, (1.94595, 18)),  # 5
        (51.4756, 1.1405, None),
        (-56.4347, 0.7, (1.72825, 28.3)),
        (75.9887, d8, None),
        (20.7439, 3.033, (1.80998, 40.9)),
        (-112.6495, 0.2922, None),  # 10
        (13.9339, 3.5211, (1.72916, 54.7)),
        (-141.736, 1.4681, (2.001, 29.1)),
        (11.2002, 3.6644, None),
        (INF, 2.6027, None),  # 14: stop
        (22.1882, 1.9246, (1.5176, 63.5)),  # 15
        (-80.7684, d16, None),
        (40.2524, 0.6, (1.7725, 49.6)),
        (17.314, d18, None),
        (-23.0443, 0.7, (1.48749, 70.4)),
        (-50.2035, d20, None),  # 20
        (-64.6127, 2.1372, (1.84666, 23.8)),
        (-27.9667, 18.3811, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9250423B2/embodiment-1")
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
