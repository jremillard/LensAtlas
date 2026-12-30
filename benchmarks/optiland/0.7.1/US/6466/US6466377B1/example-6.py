"""Camera module lens, 3 elements, 4.6 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    2: (5.929735, -0.00999786, -0.02925155, 0.01235172),
    3: (-2.3603, -0.05814863, -0.01559045, -0.001938904),
    4: (-15.38654, -0.003498282, -0.006414351, 0.003725098),
    5: (-3.993883, -0.00826172, -0.002446294, 0.002020822),
    6: (0.0, -0.01754035, 0.00825534, -7.942635e-05),
    7: (-0.5831106, 0.002566225, -0.002035686, 0.001209266),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.23, None),  # 1
    (-2.852, 1.0, 1.49),
    (-1.087, 0.1, None),
    (2.953, 0.8, 1.62),
    (1.029, 0.68, None),  # 5
    (166.826, 1.46, 1.49),
    (-2.399, 0.0, None),
    (INF, 1.95, 1.52),
    (INF, 1.8332, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6466377B1/example-6")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "even_asphere",
                "conic": conic,
                "coefficients": [0.0, *terms],  # starts with r^2
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material=IdealMaterial(index) if index else "air",
            is_stop=i == min(STOP, len(table)),
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", EPD)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def focal_length(lens):
    """1 / power, so that it does not depend on the last medium and direction."""
    y, u = lens.paraxial.marginal_ray()
    index = value(lens.surfaces.n(WAVELENGTH)[-2])
    return -value(y[1]) / (value(u[-2]) * index)


def focus(lens):
    """Paraxial, from the last row of the table."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["f_element1"] = focal_length(build(ROWS[1:3], first=2))
out["f_element2"] = focal_length(build(ROWS[3:5], first=4))
out["f_element3"] = focal_length(build(ROWS[5:7], first=6))
print(json.dumps(out))
