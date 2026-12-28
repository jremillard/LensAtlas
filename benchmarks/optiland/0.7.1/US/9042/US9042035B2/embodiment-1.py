"""US9042035B2/embodiment-1: miniature camera lens, 5 elements, 7.501 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.501 / 1.87
HALF_FIELD = 33.29

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.1, 1.54, (1.53113, 55.75)),  # 1
    (-27.74, 0.0, None),
    (INF, 0.451, None),  # 3: stop
    (-6.112, 0.6, (1.65055, 21.53)),
    (-150.0, 0.596, None),  # 5
    (3.342, 0.83, (1.53113, 55.75)),
    (4.864, 0.825, None),
    (-17.773, 1.4, (1.53113, 55.75)),
    (-2.22, 0.578, None),
    (-80.323, 0.6, (1.53113, 55.75)),  # 10
    (1.988, 0.58, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.453e-03, -6.6e-04, 1.49e-04, -4.93e-05, 0.0),
    2: (0.0, -3.742e-03, -6.4e-04, -4.103e-04, 5.289e-05, 0.0),
    4: (0.0, 5.932e-03, -8.339e-04, -5.829e-04, 1.183e-04, 0.0),
    5: (0.0, -2.38e-03, 1.889e-03, -5.921e-04, 6.452e-05, 0.0),
    6: (0.0, -1.77e-02, 8.48e-04, -1.08e-04, -4.34e-06, 0.0),
    7: (0.0, -2.625e-03, -2.52e-03, 3.209e-04, -3.026e-05, 0.0),
    8: (0.0, 8.875e-03, -1.569e-03, -1.122e-04, -5.645e-06, 0.0),
    9: (-6.04, -8.283e-03, 3.113e-03, -7.163e-04, 4.476e-05, 0.0),
    10: (0.000066, -2.73e-02, 2.464e-03, -3.368e-04, 1.687e-05, 0.0),
    11: (-6.731, -1.562e-02, 1.476e-03, -1.22e-04, 4.887e-06, -7.65e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042035B2/embodiment-1")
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
