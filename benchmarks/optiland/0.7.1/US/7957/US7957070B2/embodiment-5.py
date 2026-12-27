"""US7957070B2/embodiment-5: zoom lens, 6 elements, 4.41 to 20.77 mm, f/2.51 to 6.09. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5  # not given in the patent

POSITIONS = {  # focal length, F-number, d4, d10, d12
    1: (4.41, 2.51, 15.782, 4.6, 2.013),
    2: (9.57, 3.59, 5.332, 9.75, 2.349),
    3: (20.77, 6.09, 0.88, 21.886, 1.9),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (20.0, -3.82228e-04, 1.611e-05, -2.86224e-07, 1.83919e-09),
    2: (-0.630061, -1.87645e-04, 4.09565e-06, 9.01119e-07, -2.0778e-08),
    3: (0.582719, 4.08756e-05, -1.05486e-05, 3.81277e-07, -5.90413e-09),
    6: (0.742552, -1.88762e-03, -1.08777e-04, -1.38619e-06, -1.22583e-06),
    7: (-18.9121, -1.03424e-03, -5.42931e-05, -6.62005e-06, -4.42598e-07),
    11: (-20.0, -2.23021e-04, -1.91394e-05, 2.70836e-06, -5.95498e-08),
    12: (4.10525, 5.73254e-04, -5.25225e-05, 4.53761e-06, -8.8555e-08),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius, thickness, (index, Abbe number)."""
    return [
        (51.004, 1.0, (1.85135, 40.105)),  # 1
        (5.314, 1.785, None),
        (9.137, 1.561, (2.00178, 19.3)),
        (15.749, d4, None),
        (INF, 0.0, None),  # 5: stop
        (6.0, 1.598, (1.58247, 56.335)),
        (-15.365, 0.1, None),
        (8.026, 1.533, (1.87104, 41.305)),
        (-9.264, 0.4, (1.71899, 28.695)),
        (3.497, d10, None),  # 10
        (70.076, 1.638, (1.69362, 50.541)),
        (-13.716, d12, None),
        (INF, 0.3, (1.5168, 64.198)),
        (INF, 0.72, None),
        (INF, 0.5, (1.56883, 56.044)),  # 15
        (INF, 0.6, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7957070B2/embodiment-5")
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


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
print(json.dumps(out))
