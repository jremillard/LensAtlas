"""Camera lens, 10 elements, 100 mm, f/1.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 9.6182e-07, 1.5558e-10, 9.1534e-15, 5.7286e-19),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (242.7225, 10.709, 1.6228),  # 1
    (95.0823, 44.6429, None),
    (1269.4171, 25.0188, 1.6223),
    (-272.5227, 9.2857, None),
    (344.7205, 13.5714, 1.80518),  # 5
    (-1839.869, 3.5714, None),
    (-466.1647, 5.8929, 1.66998),
    (103.5518, 27.5433, None),
    (92.8098, 26.25, 1.816),
    (-241.6409, 0.5532, None),  # 10
    (-735.4914, 5.4714, 1.58904),
    (129.798, 14.0029, None),
    (INF, 18.8214, None),
    (-76.2543, 8.2004, 1.504),
    (-97.1871, 8.9286, None),  # 15
    (-80.7619, 5.6336, 1.84666),
    (268.1878, 26.1268, 1.7725),
    (-90.0288, 0.3571, None),
    (-15386.1909, 18.6429, 1.816),
    (-116.8505, 134.285831, None),  # 20
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US4770512A/embodiment-5")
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
