"""US5737129A/embodiment-1: zoom lens, 10 elements, 28.809 to 67.212 mm, f/3.97 to 7. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d6, d20
    1: (28.8095, 3.97, 19.9552, 18.9477),
    2: (47.372, 5.43, 7.5865, 30.3564),
    3: (67.2116, 7, 1.92, 42.5501),
}


def rows(d6, d20):
    """Surfaces 1 to 20: radius, thickness, (index, Abbe number)."""
    return [
        (63.3724, 1.408, (1.79668, 45.37)),  # 1
        (17.7251, 3.456, None),
        (43.0885, 1.28, (1.79668, 45.37)),
        (22.3649, 2.304, None),
        (20.8322, 3.84, (1.7552, 27.61)),  # 5
        (48.3638, d6, None),
        (23.4195, 2.56, (1.62041, 60.14)),
        (-1538.6685, 1.92, None),
        (16.8352, 4.48, (1.58913, 61.09)),
        (-21.9271, 1.92, (1.80458, 25.5)),  # 10
        (-78.5857, 0.64, None),
        (-27.164, 1.28, (1.80384, 33.89)),
        (19.695, 0.64, None),
        (32.779, 2.304, (1.62588, 35.7)),
        (-18.1778, 0.64, None),  # 15
        (INF, 4.48, None),  # 16: stop
        (-21.8111, 2.304, (1.7552, 27.61)),
        (-15.9148, 4.48, None),
        (-10.1409, 1.536, (1.79668, 45.37)),
        (-27.8518, d20, None),  # 20
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5737129A/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
