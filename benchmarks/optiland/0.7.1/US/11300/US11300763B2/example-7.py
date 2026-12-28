"""US11300763B2/example-7: telephoto lens, 20 elements, 789.82 mm, f/5.88. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 16
EPD = 789.82 / 5.88
HALF_FIELD = 1.57

ROWS = [  # radius, thickness, (index, Abbe number)
    (225.654, 11.32, (1.59349, 67)),  # 1
    (2469.202, 184.69, None),
    (98.977, 12.83, (1.43387, 95.1)),
    (-192.506, 0.2, None),
    (-220.566, 1.8, (1.85478, 24.8)),  # 5
    (164.47, 1.0, None),
    (83.667, 7.41, (1.43387, 95.1)),
    (565.944, 18.66, None),
    (90.641, 5.2, (1.89286, 20.4)),
    (2008.811, 0.41, None),  # 10
    (-10922.623, 1.2, (1.8042, 46.5)),
    (46.022, 8.57, (1.43875, 94.7)),
    (676.931, 2.0, None),
    (646.937, 1.62, (1.8042, 46.5)),
    (98.935, 50.26, None),  # 15
    (INF, 22.0, None),  # 16: stop
    (207.606, 2.09, (1.43875, 94.7)),
    (-167.383, 1.0, None),
    (103.573, 2.85, (2.00069, 25.5)),
    (-153.956, 1.76, (1.72916, 54.7)),  # 20
    (42.557, 2.86, None),
    (-79.511, 1.62, (1.72916, 54.7)),
    (92.583, 2.5, None),
    (59.043, 2.74, (1.62588, 35.7)),
    (-388.216, 2.0, None),  # 25
    (138.802, 4.36, (1.66565, 35.6)),
    (-35.745, 1.2, (1.59522, 67.7)),
    (52.963, 0.2, None),
    (49.235, 5.06, (1.66565, 35.6)),
    (-45.137, 1.2, (1.94595, 18)),  # 30
    (554.146, 2.0, None),
    (INF, 2.0, (1.51633, 64.1)),
    (INF, 30.69, None),
    (147.955, 5.79, (1.51742, 52.4)),
    (-35.983, 1.2, (1.59522, 67.7)),  # 35
    (-227.566, 1.85, None),
    (-50.132, 2.0, (1.497, 81.5)),
    (-99.04, 82.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -6.52695e-10, -2.94089e-14, 6.84453e-19, -4.68155e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11300763B2/example-7")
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
