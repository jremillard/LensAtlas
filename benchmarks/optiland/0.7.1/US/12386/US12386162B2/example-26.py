"""US12386162B2/example-26: camera lens, 13 elements, 51.6 mm, f/1.44. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 13
EPD = 51.6 / 1.44
HALF_FIELD = 22.7

ROWS = [  # radius, thickness, (index, Abbe number)
    (-171.72474, 2.0, (1.62588, 35.7)),  # 1
    (35.44631, 5.392, (1.94594, 18)),
    (74.33039, 6.97, None),
    (-53.50931, 3.61, (1.7552, 27.6)),
    (91.70821, 0.2, None),  # 5
    (74.06522, 7.512, (1.90265, 35.7)),
    (-104.97613, 0.1, None),
    (56.97323, 7.742, (1.85135, 40.1)),
    (-173.82221, 0.2, None),
    (38.89486, 12.894, (1.59319, 67.9)),  # 10
    (-34.37837, 1.5, (1.74077, 27.7)),
    (37.65571, 4.597, None),
    (INF, 13.416, None),  # 13: stop
    (-22.59808, 1.1, (1.64769, 33.7)),
    (-145.29857, 1.447, None),  # 15
    (85.83165, 6.797, (1.77377, 47.2)),
    (-32.92442, 1.0, None),
    (-62.36306, 6.4, (1.49782, 82.6)),
    (-26.53221, 2.5, None),
    (-15532.876, 5.451, (1.94594, 18)),  # 20
    (-42.26207, 4.169, (1.7552, 27.6)),
    (1509.2176, 3.688, None),
    (-47.39475, 1.9, (1.88202, 37.2)),
    (INF, 10.5, None),
    (INF, 1.6, (1.5168, 64.1)),  # 25
    (INF, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 1.10048e-06, 1.15261e-10, 4.34134e-12, -9.02791e-16),
    9: (0.0, 2.5348e-06, -1.36378e-09, 6.90741e-12, -6.44423e-15),
    16: (0.0, -2.74525e-06, 1.7116e-08, -1.40699e-11, 1.45752e-14),
    17: (0.0, 1.20601e-05, 1.19411e-08, 3.7442e-11, -3.48136e-14),
    23: (0.0, 1.37602e-06, -3.97295e-09, 7.39073e-12, -9.76367e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US12386162B2/example-26")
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
# From surface 24.
out["bf"] = paraxial_focus(lens) + sum(thickness for _, thickness, _ in ROWS[23:-1])
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
