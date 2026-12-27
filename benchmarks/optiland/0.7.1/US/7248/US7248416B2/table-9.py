"""US7248416B2/table-9: zoom lens, 19 elements, 12.26 to 34.36 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d11, d16, d22, d31; F/4 is assumed, no result depends on it
    1: (12.26, 4.0, 30.56, 2.77, 11.5, 38.269262),
    2: (17.96, 4.0, 15.95, 5.9, 8.62, 44.242828),
    3: (34.36, 4.0, 2.5, 12.43, 2.1, 62.478043),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 1.3779e-05, -1.808e-08, 2.2254e-11, -1.0645e-14),
    9: (-1.0, 1.2062e-05, -2.4889e-08, -2.1219e-10, 1.0481e-12),
    28: (-1.0, -1.7035e-05, -1.313e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d11, d16, d22, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (91.308, 3.3, (1.7725, 49.6)),  # 1: stop
        (24.186, 4.55, None),
        (47.162, 1.7, (1.72916, 54.7)),
        (21.41, 6.69, None),
        (-111.822, 1.5, (1.805, 41)),  # 5
        (-360.039, 7.62, None),
        (-107.92, 1.8, (1.804, 46.6)),
        (46.561, 0.1, (1.52972, 42.7)),
        (46.561, 3.39, None),
        (42.07, 3.12, (1.65012, 33.8)),  # 10
        (-910.711, d11, None),
        (46.942, 1.0, (1.84666, 23.8)),
        (21.143, 3.68, (1.517, 52.8)),
        (-46.935, 0.1, None),
        (27.005, 3.06, (1.55779, 45.8)),  # 15
        (-85.366, d16, None),
        (-87.582, 2.02, (1.805, 25.1)),
        (-23.35, 1.0, (1.804, 46.6)),
        (108.766, 0.81, None),
        (-40.143, 1.0, (1.80499, 46.8)),  # 20
        (13.963, 2.7, (1.76978, 32.1)),
        (-213.856, d22, None),
        (32.59, 4.7, (1.497, 81.6)),
        (-21.79, 0.1, None),
        (-151.933, 4.89, (1.497, 81.6)),  # 25
        (-14.615, 1.0, (1.805, 33.8)),
        (-38.844, 0.4, None),
        (-131.487, 0.1, (1.52972, 42.7)),
        (-131.487, 1.2, (1.834, 37.2)),
        (21.131, 4.83, (1.48749, 70.2)),  # 30
        (-35.81, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7248416B2/table-9")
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
