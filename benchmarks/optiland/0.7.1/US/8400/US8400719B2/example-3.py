"""US8400719B2/example-3: camera lens, 9 elements, 17 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 17 / 1.75
HALF_FIELD = 33.0735

ROWS = [  # radius, thickness, (index, Abbe number)
    (18.3395, 1.6123, (1.84666, 23.8)),  # 1
    (24.1201, 0.2, None),
    (12.5479, 1.0, (1.48749, 70.4)),
    (8.2559, 5.3521, None),
    (INF, 3.6896, None),  # 5: stop
    (-8.0655, 0.7, (1.73931, 27.4)),
    (61.9723, 0.01, (1.56732, 42.8)),
    (61.9723, 2.6695, (1.883, 40.8)),
    (-13.0614, 0.2, None),
    (19.9669, 4.4404, (1.883, 40.8)),  # 10
    (-14.4376, 0.01, (1.56732, 42.8)),
    (-14.4376, 0.7, (1.66436, 31.6)),
    (14.7839, 1.2362, None),
    (26.4799, 2.6807, (1.81195, 45.6)),
    (-35.9083, 16.499101, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -5.46482e-06, -1.05369e-07, 1.74342e-10),
    14: (0.0, 5.33899e-05, 4.21138e-07, 8.84863e-09),
    15: (-1.03675, 1.18333e-04, 2.68454e-07, 1.96446e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-3")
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
lens.surfaces.add(index=len(ROWS) + 1)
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
