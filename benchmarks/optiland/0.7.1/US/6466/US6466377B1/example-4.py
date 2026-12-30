"""Camera module lens, 3 elements, 4.21 mm, f/2.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 1
EPD = 0.21  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (4.589549, 0.1103479, -0.07527224, 0.09629993, 0.08042673),
    3: (-2.220726, -0.1264583, 0.04640025, -0.0456213, -0.001143194),
    4: (-31.38802, -0.1992003, -0.004300628, -0.01111646, -0.02305504),
    5: (-5.158782, -0.1287441, 0.02462945, -0.003967208, 0.0005707421),
    6: (-0.956635, 0.05079559, -0.03786115, 0.01115883, -0.001416765),
    7: (-0.5800868, 0.004369435, -0.0143912, 0.005728262, -0.001183067),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 0.15, None),  # 1
    (-2.051, 1.0, 1.49),
    (-1.165, 0.05, None),
    (4.982, 0.55, 1.62),
    (1.813, 0.4, None),  # 5
    (-2.652, 1.15, 1.49),
    (-1.449, 0.0, None),
    (INF, 1.95, 1.52),
    (INF, 3.3515, None),  # 9
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US6466377B1/example-4")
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
