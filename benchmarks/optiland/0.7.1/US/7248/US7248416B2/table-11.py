"""US7248416B2/table-11: zoom lens, 18 elements, 12.3 to 34.5 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d15, d21, d29; F/4 is assumed, no result depends on it
    1: (12.3, 4.0, 34.77, 2.74, 6.73, 37.910154),
    2: (20.0, 4.0, 15.44, 6.13, 5.34, 46.580968),
    3: (34.5, 4.0, 3.99, 12.28, 2.2, 61.639055),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.0, 1.3782e-05, -1.9168e-08, 2.2444e-11, -1.0758e-14),
    7: (-1.0, 7.9751e-06, -4.1761e-08, 3.8509e-11, 2.8352e-14),
    27: (-1.0, -1.6112e-05, -2.2033e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d9, d15, d21, d29):
    """Surfaces 1 to 29: radius, thickness, (index, Abbe number)."""
    return [
        (102.19, 2.1, (1.7725, 49.6)),  # 1: stop
        (27.981, 5.77, None),
        (73.019, 1.7, (1.63369, 61.1)),
        (21.41, 9.09, None),
        (8824.983, 2.09, (1.78385, 33.9)),  # 5
        (-102.798, 1.9, (1.729, 54.9)),
        (35.805, 2.93, None),
        (40.321, 2.72, (1.80518, 25.4)),
        (103.837, d9, None),
        (37.851, 1.0, (1.80518, 25.4)),  # 10
        (20.378, 3.27, (1.53586, 46.7)),
        (-176.055, 0.62, None),
        (24.445, 5.09, (1.497, 81.6)),
        (-16.937, 1.0, (1.77334, 44.4)),
        (-29.477, d15, None),  # 15
        (-41.709, 2.53, (1.84666, 23.8)),
        (-12.933, 1.0, (1.80094, 36.7)),
        (193.766, 0.91, None),
        (-37.151, 1.0, (1.804, 46.6)),
        (19.508, 2.32, (1.80518, 25.4)),  # 20
        (-331.192, d21, None),
        (48.506, 4.53, (1.497, 81.6)),
        (-18.483, 0.1, None),
        (-60.036, 4.94, (1.48749, 70.2)),
        (-13.314, 1.0, (1.80518, 25.4)),  # 25
        (-39.403, 0.1, None),
        (-240.114, 0.1, (1.52972, 42.7)),
        (-240.114, 2.03, (1.48749, 70.2)),
        (-54.185, d29, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7248416B2/table-11")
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
