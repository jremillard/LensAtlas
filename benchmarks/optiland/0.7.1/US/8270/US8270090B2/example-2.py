"""US8270090B2/example-2: zoom lens, 12 elements, 5.07 to 18 mm, f/3.52 to 5.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.07, 3.52, 40.395, 0.5, 11.7, 5.5, 1.51),
    2: (9.4, 4.62, None, 7.05, 5.15, 3.99, 3.03),
    3: (18.0, 5.17, None, 11.7, 0.5, 2.05, 4.97),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -7.00709e-05, -2.05451e-06, 5.32718e-08, -1.05841e-09),
    6: (0.0, -1.04156e-04, -1.34664e-06, 0.0, 0.0),
    7: (0.0, -3.78501e-05, -1.99585e-06, 5.28166e-08, -9.43976e-10),
    13: (0.0, -1.004e-04, -2.48065e-05, 5.44127e-06, -1.24851e-07),
    14: (0.0, 2.01933e-04, -2.70624e-05, 7.50465e-06, -2.28331e-07),
    16: (0.0, -5.08693e-04, -2.87324e-05, 4.03028e-06, -2.26882e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (45.416, 0.8, (2.00069, 25.46)),  # 1
        (9.417, 2.15, None),
        (INF, 8.2, (2.00069, 25.46)),
        (INF, 0.3, None),
        (16.426, 2.83, (1.76802, 49.24)),  # 5
        (-19.89, 0.5, (1.84666, 23.78)),
        (-20.766, d7, None),
        (132.028, 0.5, (1.883, 40.76)),
        (7.73, 1.1, None),
        (-18.656, 0.45, (1.883, 40.76)),  # 10
        (9.229, 1.03, (1.92286, 20.88)),
        (18612.351, d12, None),
        (7.419, 1.55, (1.59201, 67.02)),
        (-382.725, 1.0, None),
        (INF, d15, None),  # 15: stop
        (7.573, 2.29, (1.62299, 58.12)),
        (-8.645, 0.54, (1.92286, 20.88)),
        (-13.989, d18, None),
        (-19.406, 0.5, (2.0033, 28.27)),
        (4.287, 2.4, (1.497, 81.54)),  # 20
        (14.998, 0.9, None),
        (17.389, 1.81, (1.84666, 23.78)),
        (-263.974, 3.46, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.5, None),  # 25
        (INF, 0.5, (1.5168, 64.2)),
        (INF, 0.37, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle):
    lens = Optic("US8270090B2/example-2")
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
