"""US5731910A/table-1: camera zoom adapter, 4 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.546074  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, object distance, d6, S2
    1: (0.935, 54.326, 54.717, 44.957),
    2: (0.935, 24.792, 60.949, 68.219),
    3: (0.935, 18.698, 52.126, 83.136),
    4: (0.935, 19.428, 41.766, 92.766),
    5: (0.935, 21.257, 32.256, 100.447),
    6: (0.935, 23.149, 23.676, 107.135),
    7: (0.935, 24.894, 15.875, 113.191),
    8: (0.935, 26.459, 8.708, 118.793),
    9: (0.935, 27.856, 2.06, 124.044),
}


def rows(d6, S2):
    """Radius, thickness, index at the e line."""
    return [
        (207.09, 5.1, 1.60994),  # 1
        (-16.555, 2.9, 1.67764),
        (-41.726, d6, None),
        (41.129, 4.97, 1.60994),
        (-16.555, 3.03, 1.67764),  # 5
        (-53.884, S2, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US5731910A/table-1")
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


def paraxial_focus(lens):
    """From the last surface before the image plane."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"image_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
