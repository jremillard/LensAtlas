"""US12443007B2/table-1: wide-angle lens, 11 elements, 8.245 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 8.245 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (47.31611, 1.0, (1.64, 60.08)),  # 1
    (13.1579, 2.0, None),
    (29.47403, 2.0, (1.58313, 59.38)),
    (11.41031, 4.189, None),
    (33.85309, 1.0, (1.497, 81.61)),  # 5
    (9.64903, 5.29, None),
    (79.97125, 1.912, (1.68948, 31.02)),
    (-31.88721, 1.5, None),
    (-129.82787, 5.652, (1.53996, 59.46)),
    (15.35252, 6.006, (1.52841, 76.45)),  # 10
    (-15.86867, 0.75, None),
    (INF, 6.858, None),  # 12: stop
    (56.42018, 1.345, (1.91082, 35.25)),
    (10.34556, 3.123, (1.7495, 35.33)),
    (43.42567, 0.1, None),  # 15
    (18.66865, 5.643, (1.4971, 81.56)),
    (-15.98781, 0.1, None),
    (32.53082, 1.0, (1.91082, 35.25)),
    (11.11491, 7.426, (1.497, 81.61)),
    (-45.34171, 9.6, None),  # 20
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 2.329, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A12
    3: (0.0, 3.1828316e-04, -1.6229715e-05, -1.1899634e-06, 6.9928956e-08, 6.5692759e-09, -3.8726298e-11, -3.2338945e-11, 1.2008502e-12, 4.1315047e-14),
    4: (0.0, 1.427926e-04, -9.3980682e-06, -1.3213442e-06, -2.9808333e-08, -1.1042903e-08, 1.1461441e-09, 2.351889e-10, -5.4981548e-12, -9.5738019e-13),
    7: (0.0, -2.5328517e-04, 0.0, 1.751774e-06, 0.0, 2.0597617e-08, 0.0, -1.8405069e-10, 0.0, 0.0),
    8: (0.0, -1.687825e-04, 0.0, 1.7114963e-06, 0.0, 4.8979619e-09, 0.0, -1.2961657e-10, 0.0, 0.0),
    16: (0.0, 5.6317909e-06, 0.0, -9.2577997e-08, 0.0, 4.3961119e-10, 0.0, -2.0075502e-11, 0.0, 0.0),
    17: (0.0, 1.0552321e-04, 0.0, -2.8300559e-07, 0.0, 2.1421643e-09, 0.0, -4.4004649e-11, 0.0, 0.0),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12443007B2/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
