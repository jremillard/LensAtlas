"""US8922903B2/example-7: zoom lens, 15 elements, 1 to 1.7 mm, f/2.2 to 2.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d14, d16, d18, d25, d29
    1: (1.0, 2.2, 0.5502, 0.0859, 0.0403, 0.1581, 0.1729, -0.000394),
    2: (1.304, 2.52, 0.2695, 0.0921, 0.113, 0.2637, 0.2691, -0.000364),
    3: (1.7, 2.87, 0.0202, 0.3829, 0.2516, 0.1897, 0.1629, -0.000294),
}


def rows(d9, d14, d16, d18, d25, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (1.6501, 0.0902, (1.72342, 37.95)),  # 1: stop
        (-29.4238, 0.2951, None),
        (-16.486, 0.0351, (1.497, 81.54)),
        (0.6847, 0.0701, None),
        (-2.819, 0.0566, (1.58913, 61.14)),  # 5
        (-1.1005, 0.0536, None),
        (-0.8682, 0.0352, (1.72047, 34.71)),
        (0.8556, 0.0669, (1.7552, 27.51)),
        (-58.9959, d9, None),
        (1.7739, 0.0282, (1.69895, 30.13)),  # 10
        (0.6526, 0.1071, (1.497, 81.54)),
        (-3.9237, 0.0028, None),
        (0.8556, 0.0994, (1.58913, 61.14)),
        (-2.3755, d14, None),
        (0.7316, 0.0558, (1.51742, 52.43)),  # 15
        (0.4416, d16, None),
        (0.4276, 0.1126, (1.6968, 55.53)),
        (0.4648, d18, None),
        (-0.5336, 0.0351, (1.51742, 52.43)),
        (0.663, 0.1016, None),  # 20
        (1.1224, 0.1072, (1.7725, 49.6)),
        (-0.623, 0.1376, None),
        (-0.517, 0.0267, (1.53172, 48.84)),
        (0.4947, 0.1423, (1.497, 81.54)),
        (-0.8777, d25, None),  # 25
        (1.2205, 0.0699, (1.7725, 49.6)),
        (-15.5847, 0.2592, None),
        (INF, 0.421, (1.51633, 64.14)),
        (INF, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8922903B2/example-7")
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
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
print(json.dumps(out))
