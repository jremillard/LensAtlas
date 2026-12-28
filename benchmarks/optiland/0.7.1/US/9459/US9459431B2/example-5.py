"""US9459431B2/example-5: wide-angle lens, 3 elements, 2.619 mm, f/4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
IMAGE_RADIUS = -8.0
STOP = 4
EPD = 2.619 / 4
HALF_FIELD = 85.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (5.8638, 0.8122, (1.563907, 42.9)),  # 1
    (9.7458, 0.7683, None),
    (-79.0898, 0.941, (1.632, 23.4)),
    (INF, 0.9983, (1.53048, 55.7)),  # 4: stop
    (-1.1172, 0.2, None),  # 5
    (-36.5727, 0.8, (1.632, 23.4)),
    (6.6137, 1.4998, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (1.169764, -3.55e-03, -1.55e-03, 2.73e-04, -1.17e-05, 4.44e-10),
    2: (11.05146, 6.1645e-02, -2.671e-02, 1.7441e-02, -6.44e-03, 1e-03),
    3: (-30.0, 2.97086e-01, -6.1804e-01, 5.91081e-01, -2.5029e-01, -2.11e-03),
    5: (-17.7084, -4.8344e-01, 2.07365e-01, 6.00891e-01, -1.37669e+00, 7.29e-01),
    6: (-17.4896, 2.53486e-01, -3.667e-01, 1.76832e-01, 1.9771e-02, -3.58e-02),
    7: (12.82631, 5.1465e-02, -5.884e-02, 2.0452e-02, -3.44e-03, 4.61e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9459431B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1, radius=IMAGE_RADIUS)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
