"""US9720212B2/example-2: zoom lens, 10 elements, 10.3 to 17.46 mm, f/3.6 to 4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 11

POSITIONS = {  # focal length, F-number, d7, d11, d13, d19
    1: (10.3, 3.598, 18.2, 2.2, 6.279, 16.160131),
    2: (14.0, 3.798, 7.663, 2.228, 6.251, 20.513255),
    3: (17.46, 4.0, 1.855, 2.262, 6.217, 24.577363),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.275, 4.25436e-05, -1.2806e-07, 2.90672e-10, -2.67812e-13),
    5: (0.0, 4.81249e-05, -1.0206e-06, 5.38838e-09, -1.98595e-11),
    13: (0.0, 8.27487e-05, -3.70385e-06, 1.8969e-07, -4.71357e-09),
    15: (0.0, 1.44962e-04, 1.29064e-07, 3.54513e-09, -3.82904e-11),
}  # fmt: skip


def rows(d7, d11, d13, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (71.1327, 1.8, (1.8042, 46.5)),  # 1
        (15.609, 7.79, None),
        (-166.1898, 1.2, (1.7725, 49.6)),
        (15.0839, 0.15, (1.52421, 51.4)),
        (14.1544, 3.82, None),  # 5
        (23.1992, 6.0, (1.71736, 29.5)),
        (-173.849, d7, None),
        (12.6607, 0.75, (1.91082, 35.3)),
        (7.843, 3.95, (1.58913, 61.2)),
        (-39.7982, 1.0, None),  # 10
        (INF, d11, None),  # 11: stop
        (-94.1194, 1.0, (1.55332, 71.7)),
        (39.3323, d13, None),
        (29.7065, 4.25, (1.55332, 71.7)),
        (-12.6172, 1.72, None),  # 15
        (-40.902, 0.8, (1.91082, 35.3)),
        (20.5384, 0.6, None),
        (34.1119, 3.12, (1.497, 81.6)),
        (-33.9471, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US9720212B2/example-2")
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
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
