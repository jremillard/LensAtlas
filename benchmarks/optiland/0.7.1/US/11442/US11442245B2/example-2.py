"""US11442245B2/example-2: camera lens, 9 elements, 48.54 mm, f/3.55. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 48.54 / 3.55

ROWS = [  # radius, thickness, (index, Abbe number)
    (62.547, 1.01, (1.6727, 32.1)),  # 1
    (15.881, 3.18, (1.83481, 42.74)),
    (73.497, 4.16, None),
    (INF, 5.69, None),  # 4: stop
    (-32.001, 1.01, (1.59551, 39.24)),  # 5
    (21.113, 3.64, (1.8919, 37.13)),
    (-30.54, 1.15, None),
    (-16.24, 1.64, (1.53172, 48.84)),
    (45.122, 5.94, (1.6516, 58.55)),
    (-18.24, 0.51, None),  # 10
    (-22.499, 1.57, (1.80625, 40.91)),
    (-24.003, 4.74, None),
    (-24.421, 3.34, (1.85896, 22.73)),
    (-122.438, 5.95, None),
    (INF, 3.94, (1.90366, 31.31)),  # 15
    (-80.306, 19.63, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.064985, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 6.7903826e-05, -1.1185017e-05, 1.0368349e-06, 4.8207757e-08, -4.7498433e-09, -3.7734309e-10, -1.7108671e-11, 2.0379508e-12, 1.8912018e-13, 5.3491724e-15, -2.1765961e-16, 1.0947969e-16, -1.5644632e-17, -3.1117477e-18, 3.7210495e-19, -7.2827709e-21, -1.82048e-22),
    12: (0.0, 9.1740432e-05, -1.4976327e-05, 1.6963876e-06, 1.1403876e-08, -5.9322374e-09, -3.7059522e-10, 8.3667279e-12, 1.9843756e-12, 2.1013188e-13, 5.2973379e-15, -8.8427059e-16, -1.6450576e-16, -5.0478708e-18, 1.1876382e-20, -1.0798695e-20, 2.722753e-20, -1.634538e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11442245B2/example-2")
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
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
