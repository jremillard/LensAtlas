"""US6674582B2/example-7: microscope zoom objective, 20 elements. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 18

POSITIONS = {  # numerical aperture at the object, object distance, d2, d18, d24, d29
    1: (0.025, 157.0375, 1.3286, 2.21194, 12.8003, 82.78786),
    2: (0.02, 157.0375, 1.12623, 20.44934, 9.0681, 68.48503),
    3: (0.015, 157.0375, 1.12623, 28.60706, 0.4949, 68.90051),
}


def rows(d2, d18, d24, d29):
    """Radius, thickness, index."""
    return [
        (-40.6619, 3.0298, 1.6445),  # 1
        (50.71, 6.0238, 1.834),
        (-84.3099, 0.6973, None),
        (102.8477, 3.4742, 1.8061),
        (37.5679, 7.7321, 1.48749),  # 5
        (-68.7541, d29, None),
        (31.12, 3.6857, 1.48749),
        (-26.3141, 2.5, 1.7185),
        (-178.5261, 0.1, None),
        (43.6491, 2.5, 1.497),  # 10
        (-83.2607, d24, None),
        (262.3134, 2.0, 1.80518),
        (-13.0468, 1.0, 1.51823),
        (20.2202, 1.2996, None),
        (-13.3797, 1.5, 1.7552),  # 15
        (-17.3743, 1.6491, 1.741),
        (26.6871, d18, None),
        (INF, 5.2827, None),
        (120.4005, 3.5337, 1.497),
        (-46.3599, 0.1, None),  # 20
        (32.9683, 4.3817, 1.43875),
        (-10.1594, 1.5, 1.804),
        (-53.2667, 0.1737, None),
        (18.0412, 2.4538, 1.497),
        (149.1941, 0.2679, None),  # 25
        (12.5255, 5.8351, 1.497),
        (-13.5882, 2.5681, 1.788),
        (-45.2412, 0.1, None),
        (11.319, 2.8784, 1.56907),
        (-68.897, 0.1, None),  # 30
        (7.8311, 4.2918, 1.48749),
        (-6.4507, 1.0, 1.834),
        (8.3019, d2, None),
        (INF, 0.17, 1.521),
        (INF, 0.0, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, na, distance):
    lens = Optic("US6674582B2/example-7")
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
