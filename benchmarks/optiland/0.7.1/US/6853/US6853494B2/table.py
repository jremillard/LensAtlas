"""US6853494B2/table: stereo microscope zoom system, 8 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d3, d6, d9
    1: (1.0, 31.65, 14.7, 2.65),
    2: (1.0, 23.18, 2.64, 23.18),
    3: (1.0, 2.0, 15.35, 31.65),
}


def rows(d3, d6, d9):
    """Radius, thickness, index."""
    return [
        (29.48, 2.0, 1.72342),  # 1
        (18.62, 3.5, 1.497),
        (-176.25, d3, None),
        (-123.57, 2.0, 1.57956),
        (12.93, 3.0, 1.76182),  # 5
        (19.69, d6, None),
        (-19.69, 3.0, 1.76182),
        (-12.93, 2.0, 1.57956),
        (123.57, d9, None),
        (176.25, 3.5, 1.497),  # 10
        (-18.62, 2.0, 1.72342),
        (-29.48, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6853494B2/table")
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
    if position in (2,):  # printed only there
        out[f"m_{position}"] = beam_ratio(lens)
print(json.dumps(out))
