"""US8630045B2/example-7: zoom lens, 17 elements, 4.01 to 78.14 mm, f/1.66 to 2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d24, d31
    1: (4.01, 1.66, 0.9, 41.11, 10.37, 5.9),
    2: (78.14, 2.89, 39.86, 2.15, 10.22, 6.05),
}


def rows(d8, d15, d24, d31):
    """Surfaces 1 to 34: radius, thickness, (index, Abbe number)."""
    return [
        (-218.552, 2.0, (1.805181, 25.42)),  # 1
        (77.7717, 6.22, None),
        (261.9329, 6.6, (1.603112, 60.64)),
        (-105.2173, 0.1, None),
        (63.9117, 8.9, (1.496999, 81.54)),  # 5
        (-157.0037, 0.1, None),
        (41.8417, 5.1, (1.772499, 49.6)),
        (97.5088, d8, None),
        (40.5823, 0.85, (1.882997, 40.76)),
        (7.769, 4.75, None),  # 10
        (-28.0381, 0.7, (1.834807, 42.71)),
        (36.3338, 0.2, None),
        (16.6403, 4.4, (1.808095, 22.76)),
        (-22.8903, 0.81, (1.806098, 40.92)),
        (99.1765, d15, None),  # 15
        (INF, 3.5, None),  # 16: stop
        (54.4593, 0.86, (1.48749, 70.23)),
        (12.6119, 2.5, (1.92286, 20.88)),
        (18.8616, 2.5, None),
        (23.6069, 1.0, (1.84666, 23.78)),  # 20
        (13.2882, 5.51, (1.603112, 60.64)),
        (-36.8897, 2.5, None),
        (-13.7914, 1.0, (1.84666, 23.78)),
        (-18.5718, d24, None),
        (224.0202, 3.2, (1.51633, 64.14)),  # 25
        (-25.7384, 0.1, None),
        (41.5952, 3.71, (1.620411, 60.29)),
        (-23.4827, 0.8, (1.84666, 23.78)),
        (-167.1463, 0.1, None),
        (42.8057, 2.6, (1.603112, 60.64)),  # 30
        (688.1782, d31, None),
        (INF, 12.8, (1.701546, 41.1)),
        (INF, 3.55, (1.516798, 64.2)),
        (INF, 2.22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US8630045B2/example-7")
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
