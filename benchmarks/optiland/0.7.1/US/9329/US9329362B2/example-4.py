"""US9329362B2/example-4: camera lens, 11 elements, 23.74 mm, f/1.45. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 23.74 / 1.45

ROWS = [  # radius, thickness, (index, Abbe number)
    (96.198, 1.42, (1.48749, 70.2)),  # 1
    (39.135, 4.0, None),
    (181.44, 1.3, (1.61293, 37)),
    (27.399, 11.93, None),
    (36.435, 4.08, (2.00069, 25.5)),  # 5
    (-1126.3, 1.94, None),
    (22.894, 5.15, (1.883, 40.8)),
    (-76.171, 3.5, (1.8081, 22.8)),
    (13.753, 0.25, None),
    (14.851, 2.06, (1.713, 53.9)),  # 10
    (23.69, 2.65, None),
    (INF, 7.13, None),  # 12: stop
    (-8.922, 1.27, (1.80348, 40.4)),
    (-11.386, 0.15, None),
    (155.26, 5.81, (1.883, 40.8)),  # 15
    (-13.316, 1.21, (1.68893, 31.1)),
    (59.524, 5.56, (1.883, 40.8)),
    (-25.586, 0.9, None),
    (-91.051, 1.2, (1.8081, 22.8)),
    (249.64, 10.0, None),  # 20
    (INF, 2.8, (1.5168, 64.2)),
    (INF, 0.75763, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-0.9, 1.6085859e-04, 3.1604165e-04, 1.3528598e-04, -1.9524496e-04, 8.499003e-05, -5.8469037e-06, -5.8141716e-06, 1.2818564e-06, 1.8591384e-07, -8.3124906e-08, 2.8662325e-10, 2.7277112e-09, -2.2027007e-10, -4.1473274e-11, 6.4318314e-12, 6.6823865e-14, -5.4568937e-14, 2.5445767e-15),
    14: (-0.9, -3.8031887e-05, 9.1351152e-04, -6.7979931e-04, 4.1157887e-04, -1.4922693e-04, 2.714366e-05, 1.5049108e-06, -1.9425352e-06, 3.5630785e-07, 4.2682107e-09, -1.0368272e-08, 1.1746916e-09, 5.4804383e-11, -2.063555e-11, 1.1008282e-12, 7.1694592e-14, -9.6542271e-15, 2.8985477e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9329362B2/example-4")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
        }
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
        **extra,
    )
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
