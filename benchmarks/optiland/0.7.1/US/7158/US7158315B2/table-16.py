"""US7158315B2/table-16: zoom lens, 17 elements, 71.4 to 294 mm, f/4.05 to 5.7. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13

POSITIONS = {  # focal length, F-number, d5, d12, d31
    1: (71.4, 4.05, 2.49989, 28.21141, 53.399919),
    2: (135.0, 4.29, 31.01849, 18.59271, 57.308252),
    3: (294.0, 5.7, 43.01129, 2.50011, 87.099764),
}


def rows(d5, d12, d31):
    """Surfaces 1 to 31: radius, thickness, (index, Abbe number)."""
    return [
        (340.6588, 4.2, (1.51633, 64.14)),  # 1
        (-340.659, 13.43865, None),
        (65.1639, 1.8, (1.784696, 26.3)),
        (45.8381, 8.8, (1.496999, 81.61)),
        (-1308.92, d5, None),  # 5
        (-271.25, 1.4, (1.772499, 49.61)),
        (71.7854, 1.3, None),
        (-566.934, 1.4, (1.772499, 49.61)),
        (24.4437, 4.7, (1.84666, 23.78)),
        (133.0962, 3.75, None),  # 10
        (-46.0918, 1.4, (1.772499, 49.61)),
        (1927.614, d12, None),
        (INF, 2.0, None),  # 13: stop
        (188.6747, 3.4, (1.639999, 60.09)),
        (-72.245, 0.2, None),  # 15
        (73.7218, 6.0, (1.496999, 81.61)),
        (-38.1983, 1.4, (1.800999, 34.96)),
        (-154.661, 0.2, None),
        (32.255, 4.2, (1.517417, 52.42)),
        (143.854, 7.9, None),  # 20
        (333.5741, 1.3, (1.84666, 23.78)),
        (54.3293, 4.1, (1.48749, 70.24)),
        (-89.5707, 10.2, None),
        (256.9205, 3.6, (1.805181, 25.43)),
        (-35.5686, 1.2, (1.804398, 39.59)),  # 25
        (35.5686, 3.4, None),
        (INF, 3.1, None),
        (47.0802, 4.0, (1.639799, 34.47)),
        (-96.8946, 2.4, None),
        (-23.3234, 1.2, (1.772499, 49.61)),  # 30
        (-42.5579, d31, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US7158315B2/table-16")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
            is_stop=i == STOP,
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
