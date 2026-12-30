"""Simulator eyepiece of five Fresnel lenses with a liquid, 614 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-2.08977, 1.1414491e-09, -9.6516567e-15, 2.1890652e-20, 1.0449346e-26),
    3: (-59.6947, -2.0910701e-09, 4.9917056e-15, -1.8047121e-20, 4.555331e-26),
    6: (-5.349, -3.9532219e-10, 1.4244612e-14, -6.4169935e-20, 1.1468091e-25),
    7: (-5.349, 3.9531853e-10, -1.4244612e-14, 6.4169935e-20, -1.1468091e-25),
    10: (-3.73824, 1.6400375e-09, -3.8914129e-15, -9.1893178e-21, 4.7754644e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 12.065, 1.4917),  # 1
    (-466.2678, 1.27, None),
    (859.6884, 12.065, 1.4917),
    (INF, 12.7, None),
    (INF, 12.065, 1.4917),  # 5
    (-236.9566, 1.27, 1.53326),
    (236.9566, 12.065, 1.4917),
    (INF, 552.196, None),
    (INF, 12.065, 1.4917),
    (-316.4332, 132.7658, None),  # 10
    (1033.78, 0.0, None),  # 11
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4391495A/table-1")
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
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    return value(lens.paraxial.f2())


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bfl"] = focus(lens)
print(json.dumps(out))
