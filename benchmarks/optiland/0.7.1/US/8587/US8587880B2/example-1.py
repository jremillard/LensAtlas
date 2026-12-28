"""US8587880B2/example-1: camera lens, 8 elements, 23.72 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.72 / 2.06
HALF_FIELD = 31.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (29.787, 0.91, (1.74077, 27.8)),  # 1
    (10.216, 3.07, (1.883, 40.8)),
    (85.567, 0.9, None),
    (INF, 5.01, None),  # 4: stop
    (-15.211, 1.7, (1.883, 40.8)),  # 5
    (-11.699, 0.3, None),
    (-10.059, 0.91, (1.5927, 35.3)),
    (13.211, 7.36, (1.883, 40.8)),
    (-18.976, 0.2, None),
    (47.945, 2.5, (1.56865, 58.6)),  # 10
    (89.234, 5.13, None),
    (-12.593, 1.1, (1.80809, 22.8)),
    (-45.06, 0.2, None),
    (46.628, 3.08, (1.883, 40.8)),
    (INF, 2.8, None),  # 15
    (INF, 2.33, (1.5168, 64.2)),
    (INF, 1.19022, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 1.359265e-04, 3.7162356e-06, -6.5383916e-05, 1.2224508e-05, -6.7024023e-07, -7.0851318e-08, -1.4834043e-09, 4.694365e-10, 7.0944713e-11, 4.0056802e-12, -2.5358331e-13, -6.2786396e-14, -7.2519329e-15, -6.2665147e-16, -1.2454499e-16, 7.5045399e-18, 9.487108e-18, -7.9734604e-19),
    11: (-1.0, -3.6381176e-04, 1.5137686e-03, -1.4708597e-03, 6.8718645e-04, -1.7619011e-04, 2.2970993e-05, -1.2455617e-06, 1.7608222e-07, -6.3140576e-08, 5.2054679e-09, 6.6772864e-10, -9.4611209e-11, -3.2254692e-12, 5.9858623e-13, 2.3337864e-14, -1.1788037e-15, -3.5021994e-16, 1.8725398e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587880B2/example-1")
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
# From surface 15, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
