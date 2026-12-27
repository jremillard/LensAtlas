"""US8400719B2/example-11: camera lens, 9 elements, 16.479 mm, f/1.43. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 16.479 / 1.43
HALF_FIELD = 33.9723

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.3758, 2.2037, (1.883, 40.8)),  # 1
    (52.2556, 0.2, None),
    (36.8613, 1.0, (1.4971, 81.6)),
    (10.4848, 9.0304, None),
    (INF, 6.435, None),  # 5: stop
    (-11.3495, 0.7, (1.49461, 28.1)),
    (149.0943, 0.01, (1.56732, 42.8)),
    (149.0943, 3.0202, (1.93953, 45.2)),
    (-20.9522, 0.2, None),
    (24.5332, 4.9859, (1.87406, 46.8)),  # 10
    (-28.9302, 0.01, (1.56732, 42.8)),
    (-28.9302, 0.7, (1.45242, 27.2)),
    (16.5643, 2.3126, None),
    (35.2817, 2.692, (1.58065, 63)),
    (-38.9579, 16.497171, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    4: (0.0, 2.71431e-05, -5.5361e-07, 2.21037e-08, -2.31008e-10, 0.0, 1.78865e-14),
    14: (0.0, 1.34513e-05, -1.45457e-07, 1.79969e-09, 2.18279e-11, -4.62803e-13, 0.0),
    15: (13.2446, 1.18483e-04, -3.38852e-07, 1.29101e-08, -5.93769e-11, -3.58767e-13, 3.42944e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8400719B2/example-11")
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
