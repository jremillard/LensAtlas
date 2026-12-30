"""Ultra-short-throw projector with a built-in camera, projection path (examples 1 to 3). Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5875618  # um
STOP = 13
EPD = 0.097  # no value depends on it

ASPHERES = {  # surface: K, A1, A2, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18
    18: (-0.846, 0.0, 0.0, 0.0, -0.0001146, 0.0, 1.545e-06, 0.0, -6.64e-09, 0.0, -1.172e-11, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    19: (-79.933, 0.0, 0.0, 0.0, -0.00012, 0.0, 5.77e-07, 0.0, -1.361e-09, 0.0, 2.133e-12, 0.0, -1.464e-13, 0.0, 6.359e-16, 0.0, 0.0, 0.0, 0.0),
    22: (0.61, 0.0, 0.05599, -0.004689, -0.0001727, 3.853e-06, 6.815e-07, 4.738e-08, 2.226e-09, 5.628e-11, -2.775e-12, 0.0, -4.552e-14, 0.0, -1.41e-16, 0.0, 8.703e-20, 0.0, 1.269e-21),
    23: (-13.621, 0.0, 0.03305, -0.005388, -5.719e-05, 2.313e-06, 2.273e-07, 1.193e-08, 8.655e-10, 8.101e-11, 6.877e-12, 0.0, 2.059e-14, 0.0, -8.59e-17, 0.0, -9.809e-19, 0.0, 1.798e-22),
    24: (-2.289, 0.005244, -0.01543, -0.0001471, 3.658e-05, 0.0, -1.05e-07, 0.0, 2.281e-10, 0.0, -3.974e-13, 0.0, 4.501e-16, 0.0, -2.141e-19, 0.0, -1.296e-22, 0.0, 1.544e-25),
}  # fmt: skip

ROWS = [  # radius, thickness, index
    (INF, 2.1, 1.4585),  # 1
    (INF, 8.6, 1.8052),
    (INF, 3.3, None),
    (18.509, 5.6, 1.497),
    (-27.38, 0.15, None),  # 5
    (26.669, 2.5, 1.8061),
    (-165.454, 0.15, None),
    (10.966, 4.2, 1.4875),
    (-11.414, 2.31, 2.001),
    (10.514, 5.59, None),  # 10
    (167.938, 1.76, 1.5673),
    (-9.619, 0.15, None),
    (INF, 17.38, None),
    (30.587, 3.8, 1.4875),
    (-83.024, 0.15, None),  # 15
    (16.461, 5.0, 1.5168),
    (60.317, 5.72, None),
    (-14.868, 0.9, 1.8344),
    (32.658, 5.92, None),
    (-24.603, 6.5, 1.5688),  # 20
    (-18.109, 2.97, None),
    (-18.228, 3.0, 1.5094),
    (-63.301, 29.0, None),
    (-25.89, -162.46, "mirror"),  # 24
]


def value(x):
    return float(np.ravel(x)[0])


def build(table, distance=INF, front=1.0, first=1):
    """first: number of the first row in the lens."""
    lens = Optic("US11835696B2/projection")
    lens.surfaces.add(index=0, thickness=distance, material=IdealMaterial(front))
    for i, (radius, thickness, index) in enumerate(table, start=1):
        extra = {}
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [*terms],  # starts with r^1
            }
        lens.surfaces.add(
            index=i,
            radius=radius,
            thickness=thickness,
            material="mirror" if index == "mirror" else IdealMaterial(index) if index else "air",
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
out["f_front"] = focal_length(build(ROWS[0:13], first=1))
out["y"] = None  # this program cannot calculate it
print(json.dumps(out))
