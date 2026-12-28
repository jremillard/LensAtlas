"""US7359125B2/example-1: zoom lens, 15 elements, 14.4 to 23.8 mm, f/2.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15

POSITIONS = {  # focal length, F-number, d11, d27
    1: (14.4, 2.88, 31.93, 38.7),
    2: (18, 2.88, 16.37, 44.55),
    3: (23.8, 2.88, 1.2, 53.97),
}

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14
    4: (-0.9087, -5.1181e-07, 7.1056e-10, -1.9817e-11, 1.9226e-14, -6.0945e-18, 0.0),
    7: (-7.3795, 4.2239e-05, -7.8972e-08, 2.9788e-10, -5.9331e-13, 6.0285e-16, -7.4037e-20),
    27: (5.0164, 1.9855e-05, 6.9569e-09, 1.5384e-10, -5.8393e-13, 0.0, 0.0),
}


def rows(d11, d27):
    """Surfaces 1 to 27: radius, thickness, (index, Abbe number)."""
    return [
        (60.3937, 3.5, (1.804, 46.58)),  # 1
        (32.2703, 7.0835, None),
        (35.5, 4.0, (1.6779, 55.34)),
        (19.5117, 12.8951, None),
        (87.0449, 2.5, (1.741, 52.67)),  # 5
        (26.3306, 0.3, (1.55389, 38.09)),
        (30.2448, 12.6887, None),
        (-67.993, 2.5896, (1.49782, 82.52)),
        (48.0626, 2.0, None),
        (48.488, 5.9634, (1.8044, 39.59)),  # 10
        (-181.2948, d11, None),
        (34.6184, 1.0, (1.83481, 42.72)),
        (19.4637, 5.2931, (1.62374, 47.04)),
        (611.599, 5.86, None),
        (INF, 1.6689, None),  # 15: stop
        (-265.5383, 2.6545, (1.5168, 64.1)),
        (-47.2569, 9.0744, None),
        (-27.9322, 1.6819, (1.83481, 42.72)),
        (138.6775, 0.1, None),
        (35.6745, 4.4701, (1.57099, 50.8)),  # 20
        (-71.8719, 0.1, None),
        (27.2079, 1.3817, (1.772789, 49.45)),
        (16.4317, 8.491, (1.49782, 82.52)),
        (-53, 1.721, None),
        (1336.7107, 1.0, (1.8061, 40.94)),  # 25
        (20.3824, 6.3537, (1.58913, 61.18)),
        (-60.1135, d27, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7359125B2/example-1")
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
