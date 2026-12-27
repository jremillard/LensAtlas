"""US9678312B2/example-6: wide-angle lens, 7 elements, 3.08 mm, f/2.31. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 3.08 / 2.31

ROWS = [  # radius, thickness, (index, Abbe number)
    (68.8558, 0.78, (1.7725, 49.6)),  # 1
    (3.8087, 3.3814, None),
    (23.7653, 1.776, (1.95906, 17.47)),
    (-21.449, 0.5499, None),
    (207.8331, 2.4023, (1.755, 52.32)),  # 5
    (-7.6782, 0.15, None),
    (INF, 0.4657, None),  # 7: stop
    (-6.3146, 0.8783, (1.95906, 17.47)),
    (28.2066, 0.5677, None),
    (-136.2051, 2.5977, (1.8061, 40.93)),  # 10
    (-5.2946, 0.1717, None),
    (7.4569, 3.65, (1.618, 63.33)),
    (-8.2615, 1.716, None),
    (-5.2432, 0.9001, (1.95906, 17.47)),
    (-17.1677, 1.8187, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 1.598928e-03, -8.9298886e-03, 8.7157162e-03, -6.357801e-03, 1.859176e-03, -3.2869423e-04, 3.0763949e-04, -2.0452576e-04, 3.9003095e-05),
    11: (0.0, 8.4588071e-04, -3.1804614e-03, 2.8686715e-03, -1.6330592e-03, 3.0027135e-04, 5.50532e-05, -1.9054416e-05, -6.1129327e-06, 1.6540106e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678312B2/example-6")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "odd_asphere",
            "conic": conic,
            "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
