"""US6320702B1/embodiment-2: microscope zoom lens, 14 elements, 1 to 18.3 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, d1, d2, d3
    1: (0.0564016, 0.04798, 1.48026, 0.06562),
    2: (0.349503, 0.93879, 0.05433, 0.60073),
}


def rows(d1, d2, d3):
    """Radius, thickness, index."""
    return [
        (2.0063, 0.0317, 1.75692),  # 1
        (0.9657, 0.0433, 1.49782),
        (-3.5103, 0.0033, None),
        (0.7616, 0.0417, 1.49782),
        (1.6809, d1, None),  # 5
        (0.5664, 0.0417, 1.84666),
        (-0.7192, 0.0167, 1.67),
        (0.2667, 0.0333, None),
        (-0.3924, 0.0233, 1.90265),
        (7.902, d2, None),  # 10
        (91.3902, 0.0333, 1.60311),
        (-0.9107, 0.0033, None),
        (0.5465, 0.025, 1.7552),
        (0.2851, 0.05, 1.5924),
        (-1.4346, d3, None),  # 15
        (-0.6143, 0.025, 1.7495),
        (1.6535, 0.05, None),
        (4.1104, 0.0417, 1.84666),
        (-0.3196, 0.025, 1.62004),
        (0.7303, 1.0, None),  # 20
        (3.1703, 0.0333, 1.7552),
        (1.7016, 0.05, 1.593189),
        (-3.7548, 3.3052, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US6320702B1/embodiment-2")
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


out = {}
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
