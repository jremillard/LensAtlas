"""US8964301B2/example-3: zoom lens, 15 elements, 1 to 1.29 mm, f/2 to 2.56. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 124.547
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d11, d15, d17, d26, d30
    1: (1.0, 2.0, 0.779, 2.986, 0.356, 0.039, 0.000126),
    2: (1.19, 2.38, 0.324, 2.453, 1.132, 0.252, -0.000858),
    3: (1.29, 2.56, 0.158, 2.154, 1.507, 0.342, -0.000875),
}


def rows(d11, d15, d17, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (4.05, 0.574, (1.7725, 49.6)),  # 1: stop
        (10.945, 0.01, None),
        (3.066, 0.114, (1.7725, 49.6)),
        (1.576, 0.551, None),
        (5.62, 0.109, (1.7725, 49.6)),  # 5
        (1.974, 0.495, None),
        (-4.737, 0.088, (1.8467, 23.78)),
        (4.142, 0.823, None),
        (-2.202, 0.099, (1.6385, 55.38)),
        (15.57, 0.565, (1.5174, 52.43)),  # 10
        (-2.089, d11, None),
        (-347.233, 0.241, (1.834, 37.16)),
        (-6.021, 0.01, None),
        (4.294, 0.261, (1.804, 46.57)),
        (27.882, d15, None),  # 15
        (6.224, 0.155, (1.497, 81.54)),
        (-6.651, d17, None),
        (2.441, 0.242, (1.5955, 39.24)),
        (1.526, 0.141, None),
        (17.73, 0.165, (1.5891, 61.14)),  # 20
        (-3.879, 0.12, None),
        (-1.335, 0.07, (1.8061, 33.27)),
        (2.911, 0.396, (1.497, 81.54)),
        (-1.953, 0.12, None),
        (7.353, 0.498, (1.4875, 70.23)),  # 25
        (-1.829, d26, None),
        (4.182, 0.372, (1.5163, 64.14)),
        (-5.187, 0.909, None),
        (INF, 1.558, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8964301B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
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
    lens = build(table, focal / f_number, distance=OBJECT_DISTANCE)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 28, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[27:-1])
    )
print(json.dumps(out))
