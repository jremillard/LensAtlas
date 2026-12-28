"""US9429740B2/fig-13: zoom tube lens system, 13 elements, 82.25 to 822.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5461  # um
STOP = 1  # not given here

POSITIONS = {  # entrance pupil diameter, a1, a2, a3, a4
    1: (41.834, 2.05, 2.41, 48.81, 14.86),
    2: (17.343, 25.44, 1.6, 3.93, 37.16),
    3: (4.1507, 55.31, 0.0, 6.89, 5.92),
}


def rows(a1, a2, a3, a4):
    """Radius, thickness, index."""
    return [
        (110.262, 5.0, 1.64129),  # 1
        (-513.243, 0.1, None),
        (57.237, 11.92, 1.60993),
        (294.928, 3.91, 1.72734),
        (83.601, 54.15, None),  # 5
        (67.194, 5.0, 1.60548),
        (21.267, 8.71, None),
        (19.259, 2.5, 1.54979),
        (14.861, 12.82, None),
        (INF, 7.05, None),  # 10
        (220.437, 7.0, 1.71615),
        (-31.479, a1, None),
        (20.441, 5.5, 1.52458),
        (-13.79, 4.0, 1.74705),
        (-26.19, 11.37, None),  # 15
        (-79.829, 3.0, 1.69401),
        (-54.002, 0.02, None),
        (33.993, 3.5, 1.60548),
        (-5.387, 1.4, 1.72794),
        (-22.324, a2, None),  # 20
        (INF, a3, None),
        (-175.155, 1.0, 1.64254),
        (5.474, 2.4, 1.58482),
        (17.519, a4, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US9429740B2/fig-13")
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
for position, (epd, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), epd)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    if position in (2,):  # printed only there
        out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
