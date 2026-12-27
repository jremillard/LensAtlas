"""US7199940B2/example-6: zoom lens, 15 elements, 6.28 to 33.3 mm, f/2.9 to 4.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d12, d19, d24, d26, d30
    1: (6.28, 2.9, 2.2, 20.7197, 3.8511, 7.2599, 2.0, 1.000138),
    2: (20.0, 4.1, 20.0116, 4.682, 1.4736, 16.5136, 5.921, 1.000397),
    3: (33.3, 4.7, 30.1865, 2.4, 1.3, 23.1922, 4.7838, 1.000494),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.3, -7.4797e-06, -1.3581e-07, -4.3349e-09, 4.879e-11),
    20: (0.0, -1.9526e-04, -3.6202e-07, 2.1862e-09, -1.5049e-10),
}  # fmt: skip


def rows(d5, d12, d19, d24, d26, d30):
    """Surfaces 1 to 30: radius, thickness, (index, Abbe number)."""
    return [
        (94.9248, 1.2, (1.84666, 23.78)),  # 1
        (50.5101, 6.0, (1.816, 46.63)),
        (181.5798, 0.1, None),
        (40.5566, 5.0, (1.497, 81.61)),
        (187.2247, d5, None),  # 5
        (154.5189, 2.3, (1.79668, 45.37)),
        (7.7128, 6.55, None),
        (-27.8647, 0.9, (1.804, 46.58)),
        (13.4648, 2.3, (1.84666, 23.78)),
        (21.8957, 0.2, None),  # 10
        (19.3217, 3.1, (1.84666, 23.78)),
        (-133.2414, d12, None),
        (55.5404, 1.3, (1.801, 34.96)),
        (24.2673, 2.3, (1.497, 81.61)),
        (-25.0156, 1.2, None),  # 15
        (INF, 1.2, None),  # 16: stop
        (10.7357, 4.1, (1.56384, 60.69)),
        (-11.8874, 1.1, (1.72, 50.24)),
        (19.9745, d19, None),
        (35.0436, 3.8, (1.6779, 54.89)),  # 20
        (-13.3593, 0.1, None),
        (29.1998, 2.3, (1.48749, 70.24)),
        (-23.6547, 0.9, (1.801, 34.96)),
        (15.3609, d24, None),
        (15.0119, 2.5, (1.48749, 70.24)),  # 25
        (46.5577, d26, None),
        (INF, 1.72, (1.5168, 64.2)),
        (INF, 1.441, None),
        (INF, 0.5, (1.5168, 64.2)),
        (INF, d30, None),  # 30
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7199940B2/example-6")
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
