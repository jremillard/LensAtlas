"""US8004585B2/embodiment-15: zoom lens, 18 elements, 12.36 to 58.013 mm, f/3.53 to 5.79. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d21, d29
    1: (12.3602, 3.52521, 44.633, 0.3994, 14.0462, 2.5685, 5.3954, 14.96932),
    2: (26.7801, 4.71488, None, 11.8062, 5.7627, 3.0755, 1.9456, 27.096575),
    3: (58.013, 5.78858, None, 25.4291, 1.4326, 3.6755, 1.1682, 39.635338),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-1.08699, 1.98621e-06, 6.17544e-07, -4.81601e-08, 1.15961e-09, -1.05549e-11),
    15: (0.0, -1.4159e-05, 8.39493e-06, -2.60947e-07, 8.46868e-09, 0.0),
    16: (0.0, 1.73948e-05, 7.29318e-06, -2.08987e-07, 7.67727e-09, 0.0),
    22: (-1.89956, -2.26837e-05, 4.15838e-07, -2.91604e-08, 2.58289e-10, 7.19058e-12),
    23: (0.6666, 1.65507e-05, 2.4638e-06, -8.7879e-08, 1.26195e-09, 0.0),
}  # fmt: skip


def rows(d6, d14, d16, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (80.0, 1.2, (1.84666, 23.8)),  # 1
        (43.6966, 0.01, (1.56732, 42.8)),
        (43.6966, 3.8815, (1.62299, 58.1)),
        (157.898, 0.1, None),
        (35.1584, 4.4354, (1.58913, 61.3)),  # 5
        (154.5891, d6, None),
        (44.7472, 0.7, (1.883, 40.8)),
        (8.7505, 5.0583, None),
        (-26.4662, 0.6, (1.72916, 54.7)),
        (14.4141, 0.01, (1.56732, 42.8)),  # 10
        (14.4141, 1.5551, (1.94595, 18)),
        (25.7121, 0.1, None),
        (14.4846, 1.9257, (1.684, 31.3)),
        (51.5314, d14, None),
        (51.4331, 1.6302, (1.68863, 52.8)),  # 15
        (-25.1177, d16, None),
        (INF, 1.5, None),  # 17: stop
        (9.8331, 4.4423, (1.60311, 60.7)),
        (-33.3017, 0.01, (1.56732, 42.8)),
        (-33.3017, 0.6, (1.8061, 33.3)),  # 20
        (10.3775, d21, None),
        (26.6824, 3.1068, (1.6082, 57.8)),
        (-15.6906, 0.8068, None),
        (-67.3638, 2.7671, (1.48749, 70.4)),
        (-11.1552, 0.01, (1.56732, 42.8)),  # 25
        (-11.1552, 0.7, (1.8061, 33.3)),
        (34.7082, 2.3268, None),
        (53.6174, 2.3644, (1.84666, 23.8)),
        (-45.7026, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8004585B2/embodiment-15")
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
