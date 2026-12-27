"""US12809137B2/example-3: zoom lens, 9 elements, 13.4 to 22.78 mm, f/5.12 to 5.93. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d15, d17
    1: (13.4, 5.12, 22.21, 1.46, 22.56),
    2: (18.95, 5.59, 9.53, 3.01, 24.68),
    3: (22.78, 5.93, 4.35, 4.01, 26.09),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.3733536e-05, -9.9772455e-07, 4.9400215e-09, 0.0),
    4: (0.0, 4.850541e-06, -1.2096654e-06, -2.8986034e-08, 1.6417486e-10),
    5: (0.0, -1.4179706e-04, -1.2463577e-06, -1.6206553e-08, 1.9092893e-10),
    6: (0.0, -1.2747392e-04, -1.0039121e-06, 1.0187453e-08, -1.7909059e-11),
    7: (0.0, -3.5017847e-04, -8.7598411e-06, 1.9675551e-07, -2.7924194e-08),
    8: (0.0, -2.4506721e-04, -9.2559332e-06, 2.9448744e-07, -2.5936909e-08),
    15: (0.0, 1.1469235e-04, 5.8915653e-07, -1.1854134e-08, 1.9541e-10),
}  # fmt: skip


def rows(d6, d15, d17):
    """Surfaces 1 to 17: radius, thickness, (index, Abbe number)."""
    return [
        (28.7557, 0.9998, (1.48749, 70.24)),  # 1
        (14.918, 5.1212, None),
        (67.5307, 1.5924, (1.54436, 56.03)),
        (10.6538, 6.3817, None),
        (-65.7745, 3.5923, (1.66121, 20.35)),  # 5
        (-44.6192, d6, None),
        (-72.8305, 1.4005, (1.54436, 56.03)),
        (-13.7318, 0.0498, None),
        (INF, 5.0068, None),  # 9: stop
        (7.7442, 1.7598, (1.43875, 94.66)),  # 10
        (312.6557, 0.45, (1.76385, 48.49)),
        (10.512, 4.821, None),
        (17.5355, 4.7602, (1.52841, 76.45)),
        (-8.7599, 0.7502, (1.72916, 54.68)),
        (-13.3586, d15, None),  # 15
        (81.3638, 0.7498, (1.816, 46.62)),
        (14.5664, d17, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-3")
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
