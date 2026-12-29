"""US6816321B2/table-3: stereo microscope zoom lens, 11 elements. Optiland 0.7.1.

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
    1: (27.0, 49.35, 5.26, 50.13),
    2: (27.0, 9.02, 88.89, 6.83),
}


def rows(D1, D2, D3):
    """Radius, thickness, index."""
    return [
        (102.52, 5.07, 1.497),  # 1
        (-42.42, 2.0, 1.744),
        (-312.91, 0.1, None),
        (76.5, 4.05, 1.497),
        (-102.65, D1, None),  # 5
        (-46.18, 1.5, 1.48749),
        (20.39, 1.96, None),
        (-46.61, 1.2, 1.62041),
        (13.6, 2.67, 1.7847),
        (40.59, D2, None),  # 10
        (44.2, 2.35, 1.497),
        (-58.28, 0.1, None),
        (32.66, 5.13, 1.7495),
        (15.09, 2.99, 1.497),
        (437.12, D3, None),  # 15
        (-29.87, 4.95, 1.6727),
        (-15.67, 1.2, 1.51633),
        (43.26, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6816321B2/table-3")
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
