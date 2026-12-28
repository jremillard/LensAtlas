"""US10310240B2/data-6: zoom lens, 11 elements, 3.95 to 27.38 mm, f/1.65 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d2, d10, d16, d18, d20
    1: (3.95, 1.65, 58.2, 0.6, 40.61, 1.5, 3.14, 1.0),
    2: (14.75, 2.59, 16.4, 24.37, 8.25, 5.26, 1.98, 6.98),
    3: (27.38, 4.0, 8.98, 22.48, 0.84, 8.17, 4.43, 10.92),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0410535, -6.81622e-05, -7.56211e-07, 1.57624e-08, -1.43358e-10),
    12: (0.0, 1.19898e-04, -1.07739e-06, 2.20808e-08, -1.7364e-10),
    16: (1.58083, 1.14026e-04, 5.30962e-07, -1.70318e-08, 2.45225e-10),
}  # fmt: skip


def rows(d2, d10, d16, d18, d20):
    """Surfaces 1 to 24: radius, thickness, (index, Abbe number)."""
    return [
        (44.79, 5.01, (1.60311, 60.6)),  # 1
        (88.205, d2, None),
        (45.509, 1.2, (1.8515, 40.8)),
        (10.521, 6.56, None),
        (65.472, 0.9, (1.7725, 49.6)),  # 5
        (18.69, 4.74, None),
        (-18.602, 0.8, (1.59522, 67.7)),
        (-137.681, 0.15, None),
        (42.159, 1.92, (1.92286, 18.9)),
        (-242.367, d10, None),  # 10
        (11.959, 4.3, (1.55332, 71.7)),
        (-28.531, 2.03, None),
        (INF, 1.39, None),  # 13: stop
        (14.433, 0.5, (2.00069, 25.5)),
        (7.766, 4.46, (1.4971, 81.6)),  # 15
        (-16.473, d16, None),
        (240.359, 0.5, (1.497, 81.5)),
        (6.452, d18, None),
        (-30.0, 0.5, (1.497, 81.5)),
        (50.0, d20, None),  # 20
        (17.09, 2.71, (1.59522, 67.7)),
        (-18.58, 3.04, None),
        (INF, 1.99, (1.51633, 64.1)),
        (INF, 0.5, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US10310240B2/data-6")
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
