"""US8867146B2/table-1: camera lens, 5 elements, 36.2 mm, f/2.95. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 36.2 / 2.95
HALF_FIELD = 31.335

ROWS = [  # radius, thickness, (index, Abbe number)
    (24.2544, 2.2, (1.6779, 54.89)),  # 1
    (11.6621, 1.35, None),
    (16.4363, 2.45, (1.883, 40.76)),
    (46.2388, 0.6, None),
    (INF, 2.6, None),  # 5
    (INF, 4.0423, None),  # 6: stop
    (INF, 3.1, None),
    (-10.8832, 1.8, (1.8081, 22.76)),
    (-24.2875, 5.0, (1.755, 52.32)),
    (-13.2442, 0.2, None),  # 10
    (87.6191, 4.55, (1.59319, 67.87)),
    (-46.9312, 36.4934, None),
    (INF, 2.0, (1.5168, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6856, 0.0, 0.0, 0.0, 0.0),
    2: (0.6736, -6.8586e-05, -9.4226e-07, 7.6823e-09, -2.6651e-10),
    12: (6.9227, 2.0738e-05, 1.914e-09, 2.2006e-10, -2.5793e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8867146B2/table-1")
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
# From surface 12, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[11:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
