"""US12366729B2/example-5: telephoto lens, 19 elements, 588.007 mm, f/4.12. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 19
EPD = 588.007 / 4.12
HALF_FIELD = 2.09275

ROWS = [  # radius, thickness, (index, Abbe number)
    (421.5344, 9.5, (1.5186, 69.89)),  # 1
    (2273.4202, 10.0, None),
    (219.9159, 12.5, (1.433852, 95.25)),
    (1465.6544, 112.6586, None),
    (163.3272, 11.5, (1.433852, 95.25)),  # 5
    (-838.0975, 1.2, None),
    (-821.7653, 2.8, (1.738, 32.26)),
    (356.0157, 20.0, None),
    (106.9038, 8.5, (1.66382, 27.35)),
    (394.1116, 0.3, None),  # 10
    (359.0766, 2.0667, (1.738, 32.26)),
    (66.1994, 7.2, (1.49782, 82.57)),
    (116.1691, 46.938, None),
    (101.0494, 7.0439, (1.59349, 66.99)),
    (529.39, 3.4, None),  # 15
    (213.4123, 5.7514, (1.69895, 30.13)),
    (-792.722, 3.3197, (1.883, 40.66)),
    (81.1324, 24.7327, None),
    (INF, 2.864, None),  # 19: stop
    (-610.2519, 3.0896, (1.79504, 28.69)),  # 20
    (-102.5924, 1.7, (1.64, 60.2)),
    (103.0186, 2.7072, None),
    (-377.8312, 1.8, (1.755, 52.34)),
    (625.3973, 3.4765, None),
    (117.2113, 2.1894, (1.6727, 32.19)),  # 25
    (205.1647, 43.6025, None),
    (92.0719, 4.6883, (1.6779, 50.67)),
    (-266.4131, 1.7, (1.83481, 42.73)),
    (-358.3293, 16.4849, None),
    (INF, 1.5, (1.5168, 64.14)),  # 30
    (INF, 9.9184, None),
    (395.0122, 1.7, (1.72, 43.61)),
    (36.0213, 10.1507, (1.720467, 34.71)),
    (-53.5346, 1.0, None),
    (-51.1252, 1.7, (2.001, 29.12)),  # 35
    (400.0, 69.9789, None),
]


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12366729B2/example-5")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    lens.surfaces.add(
        index=i,
        radius=radius,
        thickness=thickness,
        material=AbbeMaterial(*glass, model="buchdahl") if glass else "air",
        is_stop=i == STOP,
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
