"""US7724427B2/table-1: stereo microscope zoom system, 9 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), a1, a2, a3, a4
    1: (23.0, 68.657, 11.189, 28.039, 0.016),
    2: (23.0, 39.472, 40.373, 12.818, 15.237),
    3: (23.0, 2.098, 77.747, 3.104, 24.951),
}


def rows(a1, a2, a3, a4):
    """Radius, thickness, index."""
    return [
        (55.83, 4.5, 1.53019),  # 1
        (-55.83, 2.3, 1.58482),
        (INF, a1, None),
        (-35.2275, 1.4, 1.74791),
        (9.173, 2.5, 1.812659),  # 5
        (25.1205, a2, None),
        (30.0675, 1.5, 1.812659),
        (15.07, 1.8, 1.48914),
        (18.969, 2.9, 1.71616),
        (-44.9896, 1.0, None),  # 10
        (INF, a3, None),
        (-47.6566, 1.3, 1.62068),
        (7.944, 2.9, 1.62408),
        (41.8692, a4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US7724427B2/table-1")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def beam_ratio(lens):
    """Height of the entering marginal ray divided by that at the last surface."""
    y, _ = lens.paraxial.marginal_ray()
    return abs(value(y[1]) / value(y[-2]))


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"m_{position}"] = beam_ratio(lens)
print(json.dumps(out))
