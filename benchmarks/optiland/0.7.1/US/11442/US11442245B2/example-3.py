"""US11442245B2/example-3: camera lens, 9 elements, 48.57 mm, f/3.6. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 48.57 / 3.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (53.722, 1.02, (1.64769, 33.79)),  # 1
    (14.54, 2.7, (1.83481, 42.74)),
    (87.028, 2.16, None),
    (INF, 6.5, None),  # 4: stop
    (-29.348, 1.01, (1.62588, 35.7)),  # 5
    (22.628, 3.64, (1.883, 40.76)),
    (-32.956, 1.32, None),
    (-17.604, 1.28, (1.51742, 52.43)),
    (52.479, 5.06, (1.60311, 60.64)),
    (-19.273, 2.15, None),  # 10
    (-22.071, 1.61, (1.774, 49.6)),
    (-24.835, 4.51, None),
    (-23.152, 1.0, (1.80518, 25.42)),
    (-90.743, 4.07, None),
    (INF, 4.29, (2.0509, 26.94)),  # 15
    (-71.873, 18.77, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.071297, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 6.4943249e-05, -1.1316437e-05, 1.0562362e-06, 4.8187085e-08, -4.6652975e-09, -3.6812189e-10, -1.6814738e-11, 2.0048613e-12, 1.8249796e-13, 4.42727e-15, -2.8190079e-16, 1.0453267e-16, -1.6007201e-17, -3.0480296e-18, 3.8315701e-19, -8.8242004e-21, -4.4275403e-23),
    12: (0.0, 8.8316681e-05, -1.4934527e-05, 1.7065143e-06, 1.218642e-08, -5.9791746e-09, -3.7924329e-10, 8.3620621e-12, 2.0028923e-12, 2.1356201e-13, 5.5988897e-15, -8.752858e-16, -1.644287e-16, -5.4791889e-18, -2.7245624e-20, -1.6842696e-20, 2.6378867e-20, -1.4787612e-21),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11442245B2/example-3")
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
