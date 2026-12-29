"""US6816321B2/table-1: stereo microscope zoom lens, 11 elements. Optiland 0.7.1.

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
    1: (22.5, 41.59, 5.31, 42.84),
    2: (22.5, 5.51, 78.67, 5.56),
}


def rows(D1, D2, D3):
    """Radius, thickness, index."""
    return [
        (61.31, 4.55, 1.497),  # 1
        (-42.17, 2.0, 1.744),
        (-775.05, 0.1, None),
        (92.37, 3.35, 1.497),
        (-92.37, D1, None),  # 5
        (-42.45, 1.5, 1.48749),
        (23.2, 1.72, None),
        (-57.04, 1.2, 1.62041),
        (12.31, 2.6, 1.7847),
        (30.51, D2, None),  # 10
        (44.65, 2.46, 1.497),
        (-44.65, 0.2, None),
        (26.4, 2.1, 1.7495),
        (13.95, 5.1, 1.497),
        (94.46, D3, None),  # 15
        (-26.6, 2.2, 1.6727),
        (-14.16, 1.2, 1.51633),
        (45.96, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6816321B2/table-1")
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
