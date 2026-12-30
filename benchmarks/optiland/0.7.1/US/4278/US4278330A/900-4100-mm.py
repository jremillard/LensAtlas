"""Mirror telephoto zoom lens, 900 to 4100 mm, 7 lenses behind one mirror. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 2
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9, d14
    1: (-8.834, -62.615, -8.63, -114.633),
    2: (-23.435, -48.014, -24.046, -99.238),
    3: (-31.172, -40.277, -36.525, -86.678),
    4: (-35.757, -35.692, -47.291, -75.823),
    5: (-38.671, -32.778, -56.902, -66.145),
    6: (-40.613, -30.836, -65.677, -57.338),
    7: (-41.95, -29.499, -73.818, -49.211),
    8: (-42.889, -28.56, -81.458, -41.651),
    9: (-43.559, -27.89, -88.692, -34.548),
    10: (-44.039, -27.41, -95.588, -27.846),
    11: (-44.382, -27.067, -102.197, -21.494),
    12: (-44.598, -26.851, -106.6, -16.731),
}

ASPHERES = {  # surface: K
    1: (-1.0,),
}  # fmt: skip


def rows(d2, d4, d9, d14):
    """Surfaces 1 to 14: radius, thickness, index."""
    return [
        (-2000.0, -785.622, "mirror"),  # 1
        (INF, d2, None),
        (INF, -6.35, 1.4339),
        (-115.75, d4, None),
        (453.68, -11.43, 1.654),  # 5
        (119.83, -6.35, 1.4339),
        (-340.45, -508.0, None),
        (-354.7, -6.35, 1.755),
        (-141.0, d9, None),
        (-1589.8, -10.16, 1.6203),  # 10
        (191.67, -0.508, None),
        (-85.05, -17.78, 1.6203),
        (167.55, -6.35, 1.755),
        (INF, d14, None),  # 14
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF):
    lens = Optic("US4278330A/900-4100-mm")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            extra = {"conic": ASPHERES[i][0]}
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    index = -index  # an odd number of mirrors: the light runs backward
    return -value(y[1]) / (value(u[-2]) * index)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
table = rows(*POSITIONS[4])
lens = build(table)
out["f_4"] = focal_length(lens)
table = rows(*POSITIONS[5])
lens = build(table)
out["f_5"] = focal_length(lens)
table = rows(*POSITIONS[6])
lens = build(table)
out["f_6"] = focal_length(lens)
table = rows(*POSITIONS[7])
lens = build(table)
out["f_7"] = focal_length(lens)
table = rows(*POSITIONS[8])
lens = build(table)
out["f_8"] = focal_length(lens)
table = rows(*POSITIONS[9])
lens = build(table)
out["f_9"] = focal_length(lens)
table = rows(*POSITIONS[10])
lens = build(table)
out["f_10"] = focal_length(lens)
table = rows(*POSITIONS[11])
lens = build(table)
out["f_11"] = focal_length(lens)
table = rows(*POSITIONS[12])
lens = build(table)
out["f_12"] = focal_length(lens)
print(json.dumps(out))
