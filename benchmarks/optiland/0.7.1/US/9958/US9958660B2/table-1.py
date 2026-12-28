"""US9958660B2/table-1: microscope relay lens, 14 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d12, d17, d19
    1: (1.0, 75.381, 3.415, 10.173, 36.44),
    2: (1.0, 83.068, 14.801, 8.351, 19.189),
    3: (1.0, 66.348, 42.985, 1.337, 14.739),
}


def rows(d12, d17, d19):
    """Radius, thickness, index."""
    return [
        (138.615, 3.0, 1.755),  # 1
        (36.813, 9.0, 1.497),
        (-39.276, 1.0, None),
        (42.085, 7.0, 1.497),
        (-146.561, 3.0, 1.8081),  # 5
        (227.079, d19, None),
        (20.465, 3.5, 1.59522),
        (59.914, d17, None),
        (92.068, 4.0, 1.8),
        (-16.442, 1.5, 1.43875),  # 10
        (19.569, 2.027, None),
        (-12.838, 1.0, 1.74951),
        (22.204, d12, None),
        (56.514, 2.0, 1.8),
        (18.473, 4.5, 1.497),  # 15
        (-34.5, 0.4, None),
        (25.864, 3.5, 1.59522),
        (-63.954, 32.131, None),
        (INF, 25.0, None),
        (-25.036, 2.7, 1.7725),  # 20
        (-179.693, 6.0, 1.497),
        (-29.929, 1.0, None),
        (-155.399, 4.0, 1.48749),
        (-34.16, -55.239, None),
        (INF, -0.0167, None),  # 25
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US9958660B2/table-1")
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
for position, (epd, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
