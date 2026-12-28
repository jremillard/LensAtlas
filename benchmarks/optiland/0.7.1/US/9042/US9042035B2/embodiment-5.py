"""US9042035B2/embodiment-5: miniature camera lens, 5 elements, 7.489 mm, f/1.87. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.489 / 1.87
HALF_FIELD = 33.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.07, 1.55, (1.53113, 55.75)),  # 1
    (-24.314, 0.0, None),
    (INF, 0.444, None),  # 3: stop
    (-6.563, 0.6, (1.65055, 21.53)),
    (-600.0, 0.62, None),  # 5
    (3.654, 0.79, (1.53113, 55.75)),
    (4.698, 0.693, None),
    (-25.676, 1.47, (1.53113, 55.75)),
    (-2.294, 0.652, None),
    (-107.285, 0.6, (1.53113, 55.75)),  # 10
    (2.057, 0.581, None),
    (INF, 0.3, (1.5168, 64.2)),
    (INF, 1.2, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -1.366e-03, -6.384e-04, 1.608e-04, -5.272e-05, 0.0),
    2: (0.0, -3.655e-03, -5.715e-04, -4.131e-04, 5.144e-05, 0.0),
    4: (0.0, 4.826e-03, -8.496e-04, -5.772e-04, 1.218e-04, 0.0),
    5: (0.0, -1.689e-03, 1.579e-03, -5.909e-04, 7.184e-05, 0.0),
    6: (0.0, -1.816e-02, 6.623e-04, -7.566e-05, -7.125e-06, 0.0),
    7: (0.0, -4.732e-03, -2.556e-03, 3.243e-04, -3.192e-05, 0.0),
    8: (0.0, 9.497e-03, -1.639e-03, -1.331e-04, -1.866e-06, 0.0),
    9: (-5.975, -8.912e-03, 3.28e-03, -7.437e-04, 4.725e-05, 0.0),
    10: (0.0001549, -2.677e-02, 2.463e-03, -3.603e-04, 1.855e-05, 0.0),
    11: (-6.569, -1.522e-02, 1.412e-03, -1.186e-04, 4.749e-06, -7.443e-08),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9042035B2/embodiment-5")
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
