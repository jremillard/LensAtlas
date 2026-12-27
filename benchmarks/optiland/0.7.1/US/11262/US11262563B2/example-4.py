"""US11262563B2/example-4: camera lens, 8 elements, 20.875 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 20.875 / 2.06
HALF_FIELD = 33.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (27.56995, 0.53, (1.68695, 30.67)),  # 1
    (12.47933, 2.4, (1.883, 39.22)),
    (50.00116, 1.0, None),
    (INF, 5.681, None),  # 4: stop
    (-12.44672, 0.52, (1.74304, 27.33)),  # 5
    (13.26214, 3.909, (1.883, 39.22)),
    (-46.78914, 0.2, None),
    (25.16512, 4.889, (1.86251, 41.75)),
    (-17.68381, 1.173, None),
    (-31.75573, 2.57, (1.5176, 63.5)),  # 10
    (-95.58334, 6.2, None),
    (-11.29951, 0.61, (1.62477, 35.52)),
    (-62.36522, 0.15, None),
    (219.94552, 1.65, (1.48749, 70.24)),
    (INF, 1.548, None),  # 15
    (INF, 1.3, (1.5168, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, 2.7557228e-06, 7.4158631e-08, 5.9431542e-09, -1.0827947e-10, 1.2249662e-12, -1.9477283e-14, 4.4573666e-16, -4.0477453e-18, 1.1441942e-20),
    9: (0.0, 1.6407358e-04, -3.3873613e-07, -1.9873992e-09, 3.1430137e-10, -6.350909e-12, 6.4091825e-14, -2.6494196e-16, 1.4342811e-18, -1.187938e-20),
    10: (0.0, 1.655967e-04, 7.1339155e-08, 6.8406721e-10, 4.1755449e-11, 8.0023031e-13, -3.2454279e-15, -3.0471935e-17, -2.2505804e-19, -1.7600906e-22),
    11: (0.0, 2.0372456e-05, 1.4728684e-06, -7.2302917e-09, 6.4601048e-11, 1.82657e-13, 2.2127411e-15, 1.3090126e-17, 6.1942496e-19, -9.3692243e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262563B2/example-4")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
