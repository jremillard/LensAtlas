"""US9739985B2/example-1: wide-angle lens, 14 elements, 5.37 mm, f/2.65. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 5.37 / 2.65
HALF_FIELD = 66.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (-7.667, 5.0, (1.491, 57.58)),  # 1: stop
    (-14.679, 7.01, None),
    (44.56, 2.0, (1.84666, 23.78)),
    (16.283, 6.61, None),
    (48.801, 1.6, (1.7725, 49.6)),  # 5
    (13.394, 0.39, (1.52516, 53.74)),
    (16.289, 7.14, None),
    (-73.236, 6.08, (1.62004, 36.26)),
    (-15.126, 4.47, (1.62299, 58.16)),
    (13.599, 8.59, (1.69895, 30.13)),  # 10
    (-47.255, 0.3, None),
    (25.535, 9.09, (1.6398, 34.46)),
    (-5136.625, 3.02, None),
    (-25.698, 0.8, (1.80518, 25.42)),
    (57.659, 0.2, None),  # 15
    (15.345, 3.71, (1.58313, 59.38)),
    (-22.489, 0.43, None),
    (82.685, 4.72, (1.48749, 70.23)),
    (-6.705, 0.9, (1.788, 47.37)),
    (-10.489, 0.2, None),  # 20
    (-36.349, 1.01, (1.90366, 31.32)),
    (14.756, 5.33, (1.48749, 70.23)),
    (-14.257, 17.11, None),
    (INF, 1.05, (1.51633, 64.14)),
    (INF, -0.009302, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A17
    1: (-9.5719853, 1.592033e-04, 6.4277187e-05, -2.6245798e-06, -7.1646538e-08, 5.1438943e-09, 9.9715036e-11, -1.1116671e-11, 1.6215062e-13, 3.4757273e-15, -7.7401079e-17, -7.935592e-19, 9.5118328e-21, 4.6228745e-22, -5.6928839e-24, 0.0),
    2: (-27.745798, 3.1483054e-03, -1.8375107e-04, 1.7446259e-06, 8.124304e-07, -3.8682623e-08, -1.491686e-09, 1.1301006e-10, 3.7654535e-13, -1.0885401e-13, -7.524583e-17, 6.9978942e-17, 9.569968e-20, -3.719298e-20, 3.8630982e-22, 0.0),
    7: (0.0, -2.9417969e-14, -3.2281069e-04, 2.9977372e-04, -1.3091277e-04, 5.2176877e-05, -1.861464e-05, 5.1016092e-06, -1.0105382e-06, 1.4477177e-07, -1.5192709e-08, 1.171367e-09, -6.4910335e-11, 2.423128e-12, -5.2884401e-14, 4.7615141e-16),
    16: (0.0, 0.0, 9.404633e-05, 0.0, 3.8512134e-06, 0.0, -3.2621542e-08, 0.0, 1.476149e-09, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 0.0, 2.7856592e-04, 0.0, 2.1936506e-06, 0.0, 3.769443e-08, 0.0, 6.9126049e-10, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739985B2/example-1")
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
# From surface 23, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[22:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
