"""US8988587B2/example-7: zoom lens, 9 elements, 2.33 to 10.49 mm, f/1.24 to 2.38. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d8, d9, d13, d17
    1: (2.33, 1.24, 37.94, 10.91, 1.49, 1.49),
    2: (3.31, 1.39, 22.14, 9.7, 1.41, 2.78),
    3: (10.49, 2.38, 2.46, 1.31, 1.6, 10.98),
}

ASPHERES = {  # surface: K, A5, A6, A7, A8, A9
    10: (-13.5685, -2.44519e-05, 0.0, -1.1781e-06, 0.0, -6.33616e-10),
    11: (-1243.56, -3.72998e-05, 0.0, -7.74988e-07, 0.0, 3.77587e-09),
}  # fmt: skip


def rows(d8, d9, d13, d17):
    """Surfaces 1 to 21: radius, thickness, (index, Abbe number)."""
    return [
        (34.312, 1.05, (1.883, 40.8)),  # 1
        (18.318, 4.88, None),
        (57.452, 0.95, (1.883, 40.8)),
        (12.565, 4.75, None),
        (53.723, 0.75, (1.83481, 42.7)),  # 5
        (15.586, 1.69, None),
        (17.188, 2.71, (1.95906, 17.5)),
        (36.904, d8, None),
        (INF, d9, None),  # 9: stop
        (17.671, 1.95, (1.75501, 51.2)),  # 10
        (91.869, 0.23, None),
        (12.75, 3.3, (1.6779, 55.3)),
        (-43.497, d13, None),
        (17.819, 0.6, (1.95906, 17.5)),
        (7.154, 1.55, None),  # 15
        (27.292, 1.43, (1.762, 40.1)),
        (-27.302, d17, None),
        (743.022, 0.7, (1.83481, 42.7)),
        (-130.843, 1.23, None),
        (INF, 2.24, (1.51633, 64.1)),  # 20
        (INF, 3.66, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8988587B2/example-7")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
            **extra,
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
print(json.dumps(out))
