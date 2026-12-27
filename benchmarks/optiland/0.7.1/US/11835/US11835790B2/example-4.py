"""US11835790B2/example-4: camera lens, 20 elements, 34 mm, f/1.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 17
EPD = 34 / 1.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (-155.827, 2.5, (1.48749, 70.2)),  # 1
    (30.791, 8.58, None),
    (203.527, 4.22, (1.883, 40.8)),
    (-235.444, 10.28, None),
    (-35.286, 2.2, (1.65412, 39.7)),  # 5
    (257.425, 10.93, (1.883, 40.8)),
    (-47.57, 1.28, None),
    (-40.647, 2.5, (1.80518, 25.4)),
    (-70.753, 0.2, None),
    (102.944, 6.95, (1.83481, 42.7)),  # 10
    (-114.773, 11.5, None),
    (74.35, 6.09, (1.8515, 40.8)),
    (-178.888, 0.29, None),
    (-210.368, 9.7, (1.53775, 74.7)),
    (-39.263, 1.81, (1.66565, 35.6)),  # 15
    (98.428, 2.73, None),
    (INF, 4.39, None),  # 17: stop
    (-128.906, 1.2, (1.66565, 35.6)),
    (20.291, 1.0, (1.60401, 20.8)),
    (21.09, 11.43, (1.59522, 67.7)),  # 20
    (-95.183, 1.83, None),
    (-43.439, 1.52, (1.66565, 35.6)),
    (-121.074, 0.2, None),
    (55.022, 7.06, (1.95375, 32.3)),
    (-63.321, 0.2, None),  # 25
    (-453.193, 4.16, (1.497, 81.5)),
    (-49.717, 1.5, (1.69895, 30.1)),
    (199.954, 1.61, None),
    (-199.896, 1.5, (1.64769, 33.8)),
    (44.386, 2.9, (1.883, 40.8)),  # 30
    (65.502, 1.99, None),
    (73.742, 4.02, (1.854, 40.4)),
    (-451.77, 1.68, None),
    (200.774, 3.0, (1.72916, 54.7)),
    (317.592, 15.0, None),  # 35
    (INF, 1.3, (1.559, 60)),
    (INF, 0.66, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.90556e-06, -3.41974e-11, 6.30171e-13, 0.0),
    2: (0.0, -2.51957e-06, -2.91073e-09, 1.394e-12, 0.0),
    32: (0.0, -6.53142e-06, -1.67754e-08, -9.2042e-11, 2.98649e-13),
    33: (0.0, 1.8609e-06, -1.46972e-08, -8.40862e-11, 2.93268e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11835790B2/example-4")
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
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 35, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[34:-1])
)
print(json.dumps(out))
