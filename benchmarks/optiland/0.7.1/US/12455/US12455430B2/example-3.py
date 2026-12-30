"""Camera lens, 14 elements, 51.6 mm, f/1.86. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 27.7419

ASPHERES = {  # surface: K, A4, A6
    7: (0.0, -1.1714e-06, 4.04242e-10),
    19: (0.0, 1.13379e-05, 1.62636e-08),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (-43.62202, 1.8, 1.95375),  # 1
    (62.41759, 5.0, 1.84666),
    (-281.93425, 0.654, None),
    (-167.37782, 5.5, 1.59319),
    (-40.10469, 0.476, None),  # 5
    (INF, 0.0, None),
    (39.95627, 0.1, 1.56093),
    (41.35117, 6.0, 1.83481),
    (-308.32218, 0.2, None),
    (32.49687, 8.5, 1.49782),  # 10
    (-50.34522, 1.5, 1.58144),
    (20.84633, 5.4, None),
    (INF, 11.043, None),
    (INF, 3.1, None),
    (-19.87542, 1.1, 1.6727),  # 15
    (-102.49215, 0.2, None),
    (349.06334, 4.8, 1.755),
    (-33.68733, 0.1, 1.56093),
    (-30.204, 1.7, None),
    (-294.17915, 6.9, 1.49782),  # 20
    (-26.73936, 3.0, None),
    (-208.87897, 3.5, 2.00069),
    (-59.64897, 4.172, None),
    (-45.02223, 2.0, 1.62004),
    (-133.33333, 2.419, None),  # 25
    (-45.0, 2.0, 1.62004),
    (224.57692, 11.236, None),
    (INF, 1.6, 1.5168),
    (INF, 1.0, None),  # 29
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd=EPD, angle=0.0, distance=INF):
    lens = Optic("US12455430B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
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
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
# From surface 27, the last one with power.
out["bf"] = focus(lens) + sum(thickness for _, thickness, _ in ROWS[26:-1])
lens = build(ROWS, angle=23.0)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
