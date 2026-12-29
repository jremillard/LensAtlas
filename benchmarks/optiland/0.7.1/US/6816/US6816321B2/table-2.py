"""US6816321B2/table-2: stereo microscope zoom lens, 11 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter (printed for the strongest magnification), D1, D2, D3
    1: (27.0, 43.98, 5.12, 49.25),
    2: (27.0, 7.94, 84.85, 5.56),
}


def rows(D1, D2, D3):
    """Radius, thickness, index."""
    return [
        (95.6, 9.17, 1.497),  # 1
        (-40.6, 2.0, 1.744),
        (-308.35, 0.1, None),
        (72.31, 4.09, 1.497),
        (-98.39, D1, None),  # 5
        (-82.59, 1.5, 1.48749),
        (17.46, 2.34, None),
        (-27.87, 1.2, 1.62041),
        (17.84, 2.67, 1.7847),
        (113.74, D2, None),  # 10
        (48.45, 2.31, 1.497),
        (-64.6, 0.1, None),
        (38.96, 5.56, 1.7495),
        (17.14, 2.82, 1.497),
        (-269.15, D3, None),  # 15
        (-33.02, 4.26, 1.6727),
        (-17.55, 3.53, 1.51633),
        (52.77, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6816321B2/table-2")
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
group = rows(*POSITIONS[1][1:])[0:5]
out["fg1"] = value(build(group, 1.0).paraxial.f2())
print(json.dumps(out))
