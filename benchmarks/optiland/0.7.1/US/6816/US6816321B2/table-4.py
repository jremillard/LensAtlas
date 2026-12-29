"""US6816321B2/table-4: stereo microscope zoom lens, 11 elements. Optiland 0.7.1.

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
    1: (22.5, 44.01, 5.11, 48.67),
    2: (22.5, 5.4, 86.89, 5.5),
}


def rows(D1, D2, D3):
    """Radius, thickness, index."""
    return [
        (70.76, 4.39, 1.497),  # 1
        (-42.39, 2.0, 1.744),
        (-478.21, 0.1, None),
        (78.22, 3.37, 1.497),
        (-104.35, D1, None),  # 5
        (-133.05, 1.5, 1.48749),
        (15.41, 3.22, None),
        (-26.68, 1.2, 1.62041),
        (15.9, 2.7, 1.7847),
        (79.38, D2, None),  # 10
        (46.72, 4.4, 1.497),
        (-75.42, 0.1, None),
        (37.82, 3.2, 1.7495),
        (17.47, 2.9, 1.497),
        (-126.8, D3, None),  # 15
        (-32.81, 1.94, 1.6727),
        (-16.8, 1.2, 1.51633),
        (47.26, 10.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6816321B2/table-4")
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
