"""US11467385B2/example-8: telephoto lens, 17 elements, 118.66 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 15
EPD = 118.66 / 2.92
HALF_FIELD = 10.33

ROWS = [  # radius, thickness, (index, Abbe number)
    (309.543, 6.87, (1.60342, 38)),  # 1
    (-56.853, 1.5, (1.91082, 35.3)),
    (-337.4, 0.2, None),
    (706.618, 4.04, (1.59282, 68.6)),
    (-103.752, 0.19, None),  # 5
    (36.947, 3.8, (1.78472, 25.7)),
    (61.026, 4.2, None),
    (45.266, 1.29, (2.00069, 25.5)),
    (28.449, 24.22, None),
    (31.551, 1.19, (2.00069, 25.5)),  # 10
    (23.542, 5.24, (1.59522, 67.7)),
    (122.935, 0.29, None),
    (39.982, 3.78, (1.59522, 67.7)),
    (-576.65, 0.47, None),
    (INF, 2.03, None),  # 15: stop
    (-46.435, 1.2, (1.8044, 39.6)),
    (30.267, 3.88, None),
    (-2325.853, 3.71, (1.74077, 27.8)),
    (-32.818, 2.99, (1.48749, 70.2)),
    (-26.802, 7.28, None),  # 20
    (-80.286, 4.5, (1.91082, 35.3)),
    (-17.723, 1.07, (1.60342, 38)),
    (76.812, 17.18, None),
    (-20.525, 1.19, (1.91082, 35.3)),
    (-75.757, 1.44, (1.85896, 22.7)),  # 25
    (-66.498, 1.18, None),
    (37.095, 4.0, (1.8081, 22.8)),
    (55.754, 4.51, (1.51633, 64.1)),
    (-314.637, 22.22, None),
    (INF, 1.5, (1.51633, 64.1)),  # 30
    (INF, 0.47, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    27: (0.0, -7.61233e-06, 7.2539e-09, -5.55141e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11467385B2/example-8")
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[28:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
