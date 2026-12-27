"""US9274326B2/embodiment-9: zoom lens, 9 elements, 3.34 to 15.559 mm, f/3.06 to 7.17. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d19
    1: (3.3396, 3.05669, 35.20015, 11.7783, 2.7343, 1.7544, 0.513846),
    2: (7.2086, 4.29141, None, 3.8537, 5.2233, 3.1038, 0.518706),
    3: (15.5586, 7.17124, None, 0.5, 15.0671, 1.2, 0.460939),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -4.56617e-03, 3.3167e-04, -1.3972e-05, 2.8968e-07, -2.20732e-09, 0.0, 0.0),
    4: (0.0, -5.0394e-03, 3.84671e-04, -1.66594e-05, 2.59018e-07, 0.0, 0.0, 0.0),
    5: (0.0, -7.41635e-04, 8.95148e-05, -9.37771e-06, 4.97634e-07, -2.23696e-08, 8.1529e-10, -1.33199e-11),
    6: (0.0, -1.01145e-03, 9.54127e-05, -1.07452e-05, 4.91533e-07, -8.38432e-09, 0.0, 0.0),
    11: (0.0, -1.59441e-02, -7.56365e-04, -5.2585e-04, 1.05299e-04, 9.47513e-07, 0.0, 0.0),
    12: (0.0, -1.46982e-02, -1.13171e-03, -4.51063e-04, 1.22256e-04, 0.0, 0.0, 0.0),
    16: (0.0, 1.11848e-02, -7.33191e-04, 1.70486e-05, -1.74139e-07, 0.0, 0.0, 0.0),
    17: (0.0, 1.69848e-02, -1.01313e-03, 9.2244e-06, 3.85349e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d15, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (24.3219, 0.3, (1.883, 40.8)),  # 1
        (6.6694, 3.0, None),
        (12.8316, 0.3, (1.8047, 41)),
        (5.2387, 0.8777, None),
        (7.7845, 1.6671, (2.102, 16.8)),  # 5
        (12.1612, d6, None),
        (INF, -0.2, None),  # 7: stop
        (3.7911, 2.8442, (1.59282, 68.6)),
        (-6.6405, 0.4, (2.00272, 19.3)),
        (-13.0846, 0.3378, None),  # 10
        (3.8226, 0.6, (1.52996, 55.8)),
        (2.652, d12, None),
        (-18.9652, 0.6, (1.74993, 45.4)),
        (-34.865, 1.0064, (1.62041, 60.3)),
        (-11.521, d15, None),  # 15
        (-7.0556, 0.5936, (1.52996, 55.8)),
        (-5.394, 0.31, None),
        (INF, 0.6, (1.5168, 64.2)),
        (INF, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US9274326B2/embodiment-9")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
