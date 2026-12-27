"""US11874443B2/embodiment-1: miniature camera lens, 7 elements, 5.59 mm, f/1.75. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 5.59 / 1.75
HALF_FIELD = 40.76

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.673, None),  # 1: stop
    (2.107, 0.855, (1.5267, 76.6)),
    (7.486, 0.165, None),
    (5.726, 0.3, (1.67, 19.39)),
    (3.916, 0.432, None),  # 5
    (25.876, 0.32, (1.67, 19.39)),
    (16.978, 0.174, None),
    (19.406, 0.35, (1.5444, 55.82)),
    (18.292, 0.513, None),
    (5.434, 0.45, (1.5661, 37.71)),  # 10
    (4.154, 0.295, None),
    (3.75, 0.6, (1.5346, 55.69)),
    (-7.159, 0.539, None),
    (-16.673, 0.485, (1.5346, 55.69)),
    (2.353, 0.586, None),  # 15
    (INF, 0.11, (1.5168, 64.21)),
    (INF, 0.315, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.77881, 1.098e-02, 2.3049e-03, -4.981e-03, 1.2119e-02, -1.4984e-02, 1.0701e-02, -4.4539e-03, 1.0032e-03, -9.5231e-05),
    3: (-59.617, 1.105e-02, -9.2045e-03, 1.699e-02, -2.7731e-02, 2.9459e-02, -1.9462e-02, 7.7124e-03, -1.6769e-03, 1.5241e-04),
    4: (9.8381, -1.6401e-02, 1.2606e-02, -2.1529e-02, 5.1101e-02, -7.1055e-02, 5.9443e-02, -2.9257e-02, 7.8338e-03, -8.8101e-04),
    5: (5.5825, -1.3057e-02, 2.5438e-02, -8.9443e-02, 2.3836e-01, -3.7438e-01, 3.5731e-01, -2.0251e-01, 6.2748e-02, -8.1484e-03),
    6: (99.0, -1.9618e-02, -2.065e-02, 2.8826e-02, -3.3225e-02, 1.9594e-02, -4.0673e-04, -6.8541e-03, 3.9357e-03, -7.3135e-04),
    7: (60.606, -2.8526e-02, 1.8699e-02, -6.8977e-02, 1.1869e-01, -1.2308e-01, 7.9185e-02, -3.017e-02, 6.2467e-03, -5.4495e-04),
    8: (-99.0, -5.7108e-02, 5.7219e-02, -1.2634e-01, 1.8008e-01, -1.6641e-01, 9.772e-02, -3.4051e-02, 6.364e-03, -4.9102e-04),
    9: (84.286, -6.6588e-02, 5.6469e-02, -7.9693e-02, 7.6814e-02, -4.9963e-02, 2.1412e-02, -5.586e-03, 7.9265e-04, -4.6829e-05),
    10: (-62.642, -4.7759e-02, 4.0834e-02, -2.7034e-02, 1.034e-02, -2.5688e-03, 3.1543e-04, 9.1679e-06, -6.2297e-06, 4.2529e-07),
    11: (-20.862, -9.0417e-02, 4.9368e-02, -2.2663e-02, 8.4294e-03, -2.6938e-03, 6.2711e-04, -8.975e-05, 6.916e-06, -2.1942e-07),
    12: (-1.7602, 2.4242e-03, -1.9369e-02, 5.9133e-03, -6.3311e-04, -3.0196e-04, 1.234e-04, -1.8299e-05, 1.2443e-06, -3.2513e-08),
    13: (-13.702, 1.0107e-01, -5.7814e-02, 1.879e-02, -4.4593e-03, 7.455e-04, -8.3894e-05, 6.0658e-06, -2.5513e-07, 4.7356e-09),
    14: (4.2007, -6.576e-02, 1.4161e-02, -8.4823e-04, -1.1117e-04, 2.5581e-05, -2.2416e-06, 1.0647e-07, -2.7077e-09, 2.8992e-11),
    15: (-8.0927, -5.5436e-02, 1.5965e-02, -3.2084e-03, 4.2535e-04, -3.6265e-05, 1.9413e-06, -6.2219e-08, 1.0763e-09, -7.6197e-12),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11874443B2/embodiment-1")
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


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
