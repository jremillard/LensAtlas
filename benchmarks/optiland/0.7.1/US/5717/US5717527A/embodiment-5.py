"""US5717527A/embodiment-5: zoom lens, 18 elements, 72.1 to 174.6 mm, f/4.47 to 5.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 23

POSITIONS = {  # focal length, F-number, d17, d22, d33
    1: (72.1, 4.47, 2.14865, 40.42375, 52.28636),
    2: (105, 4.99, 9.07345, 24.71704, 61.06827),
    3: (174.6, 5.8, 16.483, 2.65201, 75.72373),
}


def rows(d17, d22, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (98.6601, 2.5, (1.7847, 26.05)),  # 1
        (46.1863, 3.7, None),
        (85.2724, 8.2, (1.80458, 25.5)),
        (-109.4798, 0.1, None),
        (301.6851, 1.8, (1.64, 60.03)),  # 5
        (47, 9.9, None),
        (-44.4511, 1.8, (1.80384, 33.89)),
        (-148.8178, 0.1, None),
        (82.7586, 3.9, (1.74, 28.19)),
        (185.5582, 2.62544, None),  # 10
        (80.1395, 4.5, (1.77279, 49.45)),
        (-230.869, 0.1, None),
        (131.2066, 1.8, (1.74, 28.19)),
        (34.7685, 6.9, (1.49782, 82.52)),
        (-227.2212, 0.1, None),  # 15
        (57.9478, 3.5, (1.64, 60.03)),
        (198.8407, d17, None),
        (-634.3708, 1.6, (1.77279, 49.45)),
        (24.1129, 4.2, (1.7847, 26.05)),
        (77.0897, 2.1, None),  # 20
        (-88.6913, 1.6, (1.6968, 55.6)),
        (88.6913, d22, None),
        (INF, 1.0, None),  # 23: stop
        (208.1505, 3.4, (1.64, 60.03)),
        (-75.7259, 0.1, None),  # 25
        (28.8092, 6.8, (1.48749, 70.41)),
        (-38.4094, 1.4, (1.80384, 33.89)),
        (38.4094, 4.8, (1.48749, 70.41)),
        (893.946, 13.4, None),
        (251.6073, 4.3, (1.74077, 27.63)),  # 30
        (-44.6108, 16.7, None),
        (-24.1183, 1.4, (1.79668, 45.37)),
        (-90.5006, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US5717527A/embodiment-5")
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
