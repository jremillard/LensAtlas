"""US9599801B2/example-1: zoom lens, 19 elements, 10 to 15 mm, f/2.51 to 2.83. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d17, d22, d24, d33
    1: (10.0, 2.51, 18.708, 41.35, 1.507, 0.377),
    2: (11.5, 2.58, 12.206, 35.194, 9.935, 4.608),
    3: (13.0, 2.66, 7.641, 28.048, 17.689, 8.564),
    4: (15.0, 2.83, 3.472, 17.947, 26.386, 14.136),
}


def rows(d17, d22, d24, d33):
    """Surfaces 1 to 38: radius, thickness, (index, Abbe number)."""
    return [
        (52.377, 8.997, (1.6134, 44.27)),  # 1: stop
        (121.675, 0.15, None),
        (36.548, 1.959, (1.7725, 49.6)),
        (22.301, 6.323, None),
        (43.72, 1.658, (1.7725, 49.6)),  # 5
        (20.552, 7.318, None),
        (-524.574, 1.394, (1.90366, 31.31)),
        (22.776, 8.509, None),
        (35.841, 1.507, (1.84666, 23.78)),
        (22.834, 12.669, (1.6134, 44.27)),  # 10
        (-38.323, 1.492, None),
        (202.512, 1.356, (1.804, 46.58)),
        (42.301, 6.956, None),
        (-179.999, 6.09, (1.51742, 52.43)),
        (-24.344, 0.151, None),  # 15
        (-38.955, 1.206, (1.61272, 58.72)),
        (54.193, d17, None),
        (-260.474, 1.206, (1.618, 63.33)),
        (29.757, 6.193, (1.58144, 40.75)),
        (-60.48, 8.747, None),  # 20
        (44.39, 2.968, (1.62004, 36.26)),
        (323.158, d22, None),
        (74.215, 2.169, (1.48749, 70.24)),
        (-165.892, d24, None),
        (-93.815, 0.84, (1.83481, 42.72)),  # 25
        (16.996, 0.008, None),
        (17.059, 7.992, (1.52249, 59.83)),
        (-11.86, 0.074, None),
        (-11.735, 1.884, (1.804, 46.58)),
        (88.604, 5.036, (1.497, 81.54)),  # 30
        (-26.323, 1.911, None),
        (936.384, 6.781, (1.497, 81.54)),
        (-20.946, d33, None),
        (83.725, 3.286, (1.48749, 70.24)),
        (-136.141, 10.0, None),  # 35
        (INF, 52.0, (1.51633, 64.14)),
        (INF, 3.0, (1.50847, 61.19)),
        (INF, 3.617, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9599801B2/example-1")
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
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 35, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[34:-1])
    )
print(json.dumps(out))
