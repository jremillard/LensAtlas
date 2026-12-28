"""US11092780B2/data-3: camera lens, 13 elements, 76 mm, f/1.3. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 10
EPD = 76 / 1.3
HALF_FIELD = 15.89

ROWS = [  # radius, thickness, (index, Abbe number)
    (60.522, 15.85, (1.497, 81.5)),  # 1
    (-211.61, 2.8, (1.65844, 50.9)),
    (112.574, 22.21, None),
    (51.612, 5.35, (1.90366, 31.3)),
    (98.396, 0.4, None),  # 5
    (35.386, 8.91, (1.497, 81.5)),
    (141.429, 4.54, None),
    (64.164, 2.0, (1.85478, 24.8)),
    (25.87, 9.23, None),
    (INF, 3.95, None),  # 10: stop
    (-111.538, 1.49, (1.69895, 30.1)),
    (51.738, 6.09, (1.83481, 42.7)),
    (-111.907, 1.71, None),
    (-53.172, 1.58, (1.64769, 33.8)),
    (41.866, 1.0, (1.53876, 44.7)),  # 15
    (54.882, 7.41, (1.95375, 32.3)),
    (-63.186, 1.5, None),
    (105.246, 8.89, (1.90043, 37.4)),
    (-37.15, 1.67, (1.68893, 31.1)),
    (99.997, 5.11, None),  # 20
    (-46.693, 1.8, (1.59522, 67.7)),
    (-194.997, 11.5, None),
    (INF, 2.3, (1.51633, 64.1)),
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -3.10311e-06, -6.79487e-10, 8.52139e-13),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11092780B2/data-3")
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
# From surface 22, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[21:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
