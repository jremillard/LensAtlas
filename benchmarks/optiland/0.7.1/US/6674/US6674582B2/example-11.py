"""US6674582B2/example-11: microscope zoom objective, 24 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # entrance pupil diameter, object distance, d15, d21, d26, d32
    1: (1.0, 157.044, 0.38352, 12.9666, 0.41479, 30.04721),
    2: (1.0, 157.044, 6.83303, 6.74751, 10.40162, 19.83),
    3: (1.0, 157.044, 16.30202, 0.6, 0.72419, 26.18594),
}


def rows(d15, d21, d26, d32):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.848, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d32, None),
        (-22.3222, 2.3819, 1.76182),
        (-13.5988, 2.0686, 1.48749),
        (20.4538, 1.8706, None),
        (-24.0201, 1.5653, 1.64769),  # 10
        (-144.8645, 2.4303, 1.755),
        (-23.96, d26, None),
        (20.5559, 3.1779, 1.56907),
        (-52.2958, 0.1, None),
        (18.596, 3.4191, 1.497),  # 15
        (-32.7918, 1.7, 1.76182),
        (88.3292, d21, None),
        (33.2919, 2.4994, 1.80518),
        (-11.9507, 1.0451, 1.755),
        (15.2756, 1.1141, None),  # 20
        (-13.5521, 1.0, 1.755),
        (-244.4197, 1.0, 1.74077),
        (22.9975, d15, None),
        (47.5505, 4.8933, 1.43875),
        (-9.3595, 1.8, 1.834),  # 25
        (-20.6705, 0.13, None),
        (34.6252, 3.0837, 1.43875),
        (-43.7949, 0.1, None),
        (11.9025, 7.0346, 1.43875),
        (-26.4027, 1.7, 1.8061),  # 30
        (-205.695, 0.1, None),
        (11.7579, 3.7009, 1.755),
        (46.648, 1.6331, 1.58144),
        (25.5833, 0.13, None),
        (5.0915, 4.0318, 1.48749),  # 35
        (-10.8292, 1.0726, 1.834),
        (6.1723, 1.2356, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance):
    lens = Optic("US6674582B2/example-11")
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
