"""US6674582B2/example-3: microscope zoom objective, 21 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d19, d25, d30
    1: (0.025, 157.0375, 1.04004, 15.6774, 82.90536),
    2: (0.02, 157.0375, 22.99388, 10.6185, 66.01042),
    3: (0.015, 157.0375, 33.97095, 0.5006, 65.15125),
}


def rows(d19, d25, d30):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d30, None),
        (-351.2811, 2.0, 1.7185),
        (24.4619, 4.253, 1.48749),
        (-53.8545, 0.1, None),
        (24.309, 3.121, 1.6516),  # 10
        (190.2618, d25, None),
        (18.4418, 3.0602, 1.80518),
        (-18.9069, 1.4, 1.51633),
        (8.8235, 2.1489, None),
        (-9.6596, 2.3961, 1.741),  # 15
        (-5.5556, 1.5, 1.68893),
        (40.313, d19, None),
        (INF, 1.5, None),
        (-49.5166, 1.6471, 1.48749),
        (-38.4458, 0.1, None),  # 20
        (34.0757, 3.9374, 1.497),
        (-8.1097, 1.499, 1.755),
        (-36.3563, 0.1, None),
        (17.8218, 3.4674, 1.497),
        (-16.3541, 1.5, 1.6445),  # 25
        (-77.8705, 0.191, None),
        (12.6055, 4.5515, 1.497),
        (-12.361, 3.9235, 1.8061),
        (-19.8866, 0.1, None),
        (7.6127, 2.7258, 1.755),  # 30
        (35.8191, 0.1, None),
        (15.8132, 2.6665, 1.48749),
        (-7.9051, 1.0066, 1.8061),
        (9.0363, 1.2122, None),
        (INF, 0.17, 1.521),  # 35
        (INF, 0.0, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-3")
    lens.surfaces.add(index=0, thickness=distance)
    for i, (radius, thickness, index) in enumerate(table, start=1):
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == STOP,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("objectNA", na)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


out = {}
for position, (na, distance, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), na, distance)
    out[f"m_{position}"] = abs(value(lens.paraxial.magnification()))
print(json.dumps(out))
