"""US20210294073A1/example-1: camera lens, 12 elements, 78.68 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 78.68 / 1.75
HALF_FIELD = 19

ASPHERES = {  # surface: conic constant, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    14: (0.0, 0.0, -1.0088242e-06, -2.6513493e-07, 1.7071672e-08, 8.2564362e-10, -1.0054449e-12, -1.7643417e-11, 6.0868319e-13, 4.7629976e-14, 1.3561314e-17, -1.9007385e-16, 5.4134773e-18, -6.3292092e-19, 6.8084206e-21, 4.8308631e-21, -1.8685654e-22, -3.6580337e-24, 1.880646e-25),
    15: (0.0, 0.0, 1.3965451e-07, -2.3150181e-07, 1.5432308e-08, 4.7477332e-10, -8.1934546e-11, -8.2435003e-13, 1.574072e-13, 1.2547704e-14, -9.8161787e-16, -1.6440179e-17, 3.9921882e-18, -7.9972791e-20, -7.0611745e-21, 1.5944044e-22, 3.8876927e-24, 5.0171611e-25, -2.1180317e-26),
}  # fmt: skip

ROWS = [  # radius, thickness, (index, Abbe number)
    (82.3255, 4.66, (1.79952, 42.25)),  # 1
    (206.9226, 2.75, None),
    (-420.0742, 1.68, (1.72825, 28.31)),
    (227.5627, 16.34, None),
    (41.3284, 7.02, (1.755, 52.34)),  # 5
    (285.6388, 0.2, None),
    (28.5038, 8.21, (1.43875, 94.66)),
    (329.044, 1.63, (1.57099, 50.8)),
    (17.9857, 9.8099, None),
    (INF, 6.0118, None),  # 10: stop
    (-40.9786, 5.42, (1.43875, 94.66)),
    (-17.3114, 1.2, (1.6727, 32.18)),
    (-62.541, 6.01, None),
    (-146.6394, 7.26, (1.81, 41)),
    (-33.0799, 2.32, None),  # 15
    (145.617, 8.67, (1.883, 39.22)),
    (-48.319, 1.94, (1.5927, 35.31)),
    (INF, 2.33, None),
    (-105.4941, 1.3, (1.5168, 64.21)),
    (INF, 2.89, None),  # 20
    (-86.5553, 1.3, (1.64769, 33.84)),
    (INF, 20.1247, None),
    (INF, 3.2, (1.5168, 64.2)),
    (INF, 1.05, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build(angle):
    lens = Optic("US20210294073A1/example-1")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
