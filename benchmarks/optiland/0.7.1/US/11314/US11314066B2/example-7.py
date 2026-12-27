"""US11314066B2/example-7: camera lens, 16 elements, 24.7 mm, f/3.47. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 24.7 / 3.47
HALF_FIELD = 42.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (137.2611, 2.0, (1.85, 27.03)),  # 1
    (66.9538, 6.897, (1.59319, 67.9)),
    (-677.5498, 0.2, None),
    (107.1491, 4.136, (1.618, 63.34)),
    (9353.197, 2.002, None),  # 5
    (-150.8738, 2.0, (1.90265, 35.72)),
    (25.5606, 4.779, None),
    (-260.6181, 1.0, (1.816, 46.59)),
    (86.2883, 0.2, None),
    (41.4737, 5.687, (1.84666, 23.78)),  # 10
    (-48.7116, 1.0, (1.816, 46.59)),
    (54.7043, 37.63, None),
    (INF, 0.2, None),  # 13: stop
    (44.168, 2.899, (1.7725, 49.62)),
    (-280.6415, 0.2, None),  # 15
    (27.1646, 4.022, (1.59319, 67.9)),
    (-146.4206, 1.0, (1.95, 29.37)),
    (51.2305, 9.388, None),
    (50.9241, 2.999, (1.83481, 42.73)),
    (-182.3279, 2.176, None),  # 20
    (-80.2256, 1.0, (1.883, 40.66)),
    (-715.7217, 7.722, None),
    (101.2327, 2.235, (1.83481, 42.73)),
    (-257.5032, 2.215, None),
    (-283.1336, 4.085, (1.58144, 40.98)),  # 25
    (-18.4049, 1.0, (1.90366, 31.27)),
    (87.0702, 3.11, None),
    (-136.5964, 6.525, (1.59319, 67.9)),
    (-38.7359, 23.354837, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.67289e-07, -1.0326e-09, 5.37315e-12, -4.58982e-15),
    24: (0.0, 4.43454e-06, 2.09008e-08, -1.49527e-10, 8.49155e-13),
    25: (0.0, -2.21915e-05, 1.15956e-07, -1.94063e-09, 9.93961e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11314066B2/example-7")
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
