"""US8964301B2/example-6: zoom lens, 16 elements, 1 to 1.29 mm, f/2 to 2.48. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 122.333
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d12, d16, d20, d29, d33
    1: (1.0, 2.0, 0.638, 2.627, 0.517, 0.043, 0.000061),
    2: (1.19, 2.33, 0.26, 1.962, 1.327, 0.276, -0.000336),
    3: (1.29, 2.48, 0.128, 1.605, 1.72, 0.373, -0.000161),
}


def rows(d12, d16, d20, d29, d33):
    """Surfaces 1 to 33: radius, thickness, (index, Abbe number)."""
    return [
        (3.798, 0.572, (1.7725, 49.6)),  # 1: stop
        (9.712, 0.01, None),
        (2.963, 0.112, (1.7725, 49.6)),
        (1.58, 0.491, None),
        (4.051, 0.107, (1.788, 47.37)),  # 5
        (1.743, 0.533, None),
        (-5.139, 0.087, (1.8467, 23.78)),
        (3.837, 0.61, None),
        (-2.881, 0.338, (1.64, 60.08)),
        (-7.4, 0.093, None),  # 10
        (-4.021, 0.388, (1.5174, 52.43)),
        (-2.262, d12, None),
        (45.381, 0.221, (1.8, 29.84)),
        (-7.206, 0.01, None),
        (4.682, 0.234, (1.7995, 42.22)),  # 15
        (37.514, d16, None),
        (-18.133, 0.067, (1.7174, 29.52)),
        (9.238, 0.034, None),
        (5.246, 0.165, (1.7725, 49.6)),
        (-6.944, d20, None),  # 20
        (2.161, 0.311, (1.5407, 47.23)),
        (1.489, 0.153, None),
        (25.255, 0.167, (1.5891, 61.14)),
        (-3.738, 0.129, None),
        (-1.373, 0.071, (1.801, 34.97)),  # 25
        (2.968, 0.363, (1.497, 81.54)),
        (-2.124, 0.01, None),
        (5.858, 0.477, (1.497, 81.54)),
        (-1.832, d29, None),
        (3.783, 0.36, (1.5163, 64.14)),  # 30
        (-5.782, 0.919, None),
        (INF, 1.531, (1.5168, 64.2)),
        (INF, d33, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, distance=INF):
    lens = Optic("US8964301B2/example-6")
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(build(table, focal / f_number)) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
print(json.dumps(out))
