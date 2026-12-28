"""US12298594B2/example-3: microscope objective, 16 elements, 3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.248  # um
STOP = 1  # not given in the patent
EPD = 0.375004

ROWS = [  # radius, thickness, index
    (INF, 11.0094, None),  # 1
    (INF, -11.0094, None),
    (-22.3402, 1.8, 1.50859),
    (7.17567, 8.10609, None),
    (-44.43423, 3.3, 1.46801),  # 5
    (-8.70272, 0.18, None),
    (36.35888, 2.1, 1.50859),
    (10.43492, 14.55939, None),
    (282.21761, 4.8, 1.46801),
    (-70.75262, 11.35333, None),  # 10
    (-14.2695, 2.4, 1.50859),
    (-323.27566, 0.18, None),
    (132.70794, 7.8, 1.46801),
    (-22.8897, 0.18, None),
    (-138.82139, 3.0, 1.50859),  # 15
    (37.64485, 0.70327, None),
    (40.45785, 10.8, 1.46801),
    (-31.07047, 0.18, None),
    (-321.91029, 3.0, 1.50859),
    (35.04481, 1.03422, None),  # 20
    (40.75363, 8.1, 1.46801),
    (-76.13994, 0.18, None),
    (42.70689, 6.6, 1.46801),
    (-143.05865, 3.06598, None),
    (-40.96987, 2.4, 1.50859),  # 25
    (-257.26589, 0.18, None),
    (32.6875, 3.0, 1.50859),
    (19.97397, 1.6088, None),
    (23.15263, 7.2, 1.46801),
    (-317.70608, 0.18, None),  # 30
    (16.329, 6.0, 1.46801),
    (43.20947, 0.18, None),
    (10.53277, 6.3, 1.46801),
    (31.08631, 6.26999, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(rows, distance=INF):
    lens = Optic("US12298594B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(rows, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(rows)),
        )
    lens.surfaces.add(index=len(rows) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS)
out = {}
out["f"] = value(lens.paraxial.f2())
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
