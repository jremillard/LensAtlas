"""US12386162B2/example-24: camera lens, 10 elements, 51.5 mm, f/1.85. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 51.5 / 1.85
HALF_FIELD = 22.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (-47.29734, 2.0, (1.6727, 32.2)),  # 1
    (2331.0662, 3.67, None),
    (-71.21945, 4.0, (1.72916, 54.6)),
    (-42.49265, 0.1, None),
    (34.70954, 6.0, (1.804, 46.6)),  # 5
    (6260.9029, 0.947, None),
    (27.53256, 5.0, (1.59319, 67.9)),
    (40.45186, 1.5, (1.64769, 33.7)),
    (19.4803, 5.755, None),
    (INF, 14.069, None),  # 10: stop
    (-21.95759, 2.5, (1.497, 81.6)),
    (-17.9799, 0.5, None),
    (-17.33726, 1.1, (1.6727, 32.2)),
    (-65.42718, 0.387, None),
    (210.98797, 6.0, (1.75501, 51.2)),  # 15
    (-24.41048, 6.646, None),
    (79.42309, 2.5, (1.94595, 18)),
    (102.63179, 8.767, None),
    (-46.77211, 1.9, (1.84666, 23.8)),
    (-182.21442, 7.0, None),  # 20
    (INF, 1.6, (1.5168, 63.9)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.79931e-06, -1.35228e-09, 1.30531e-12, -3.27717e-15),
    15: (0.0, -1.14256e-06, -1.3037e-08, 1.13854e-10, -1.79669e-13),
    16: (0.0, 6.47116e-06, 6.32503e-09, -2.44521e-11, 2.46075e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-24")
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
# From surface 20, the last one with power.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[19:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
