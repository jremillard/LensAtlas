"""US9354426B2/embodiment-1: miniature camera lens, 6 elements, 3.33 mm, f/2.35. Optiland 0.7.1.

Written by a program from lens.md. The spot sizes, image heights and working F-number were added by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
SPOT_WAVELENGTHS = [0.486133, 0.587562, 0.656273]  # um
STOP = 1
EPD = 3.33 / 2.35
ZEMAX_EPD = 1.41636  # of the model in the video

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.118, None),  # 1: stop
    (1.952, 0.398, (1.544, 55.9)),
    (2.978, 0.069, None),
    (2.003, 0.28, (1.64, 23.3)),
    (2.167, 0.205, None),  # 5
    (4.143, 0.551, (1.544, 55.9)),
    (-3.947, 0.211, None),
    (-0.969, 0.421, (1.64, 23.3)),
    (-2.089, 0.03, None),
    (3.867, 1.105, (1.535, 56.3)),  # 10
    (-0.847, 0.03, None),
    (-16.711, 0.44, (1.535, 56.3)),
    (0.785, 0.7, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.235, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.1201, 3.5988e-03, 3.7387e-01, -1.3929e+00, 1.4094e+00, 2.0282e+00, -3.6199e+00),
    3: (-20.0, -1.7492e-01, 9.8443e-02, 6.6244e-01, -1.7257e+00, 6.6955e-01, -3.4243e-01),
    4: (-12.382, -2.6551e-01, 5.7642e-01, -1.1253e+00, 1.1555e+00, 1.4439e-02, -1.9141e+00),
    5: (-3.006, -2.5306e-01, 3.1573e-01, -2.1258e-01, 9.4103e-02, -2.7001e-01, 1.111e-01),
    6: (1.0, -1.468e-01, -1.9199e-02, 1.1489e-01, -1.691e-01, -1.1287e-01, 1.2615e-01),
    7: (0.0, -4.4328e-02, -1.6599e-01, 4.8223e-02, 9.4653e-03, 1.2137e-02, -8.1558e-03),
    8: (-1.4213, 3.3847e-01, -8.7891e-01, 1.1445e+00, -9.1578e-01, 5.9482e-01, -2.0143e-01),
    9: (-3.0569, 1.4102e-01, -2.7755e-01, 3.2138e-01, -2.4968e-01, 1.2901e-01, -2.7976e-02),
    10: (-6.3368, -1.6984e-01, 1.4944e-01, -9.9124e-02, 1.3353e-02, 1.6198e-03, 1.2524e-03),
    11: (-4.2091, -6.7672e-02, -3.0645e-02, 1.0444e-01, -8.3869e-02, 2.6536e-02, -2.7869e-03),
    12: (-20.0, -1.3442e-01, 3.8933e-02, -6.2383e-03, 7.5356e-04, 2.2005e-04, -5.2957e-05),
    13: (-5.1631, -7.5325e-02, 2.4095e-02, -5.892e-03, 1.0269e-03, -1.1564e-04, 5.9417e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9354426B2/embodiment-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())

# The Buchdahl curve of AbbeMaterial gives the indices that lens.md lists for the spot sizes.
# Real rays: the chief ray, and 6 rings of 6, 12, ... 36 rays
rings = [(i / 6, 2 * np.pi * k / (6 * i)) for i in range(1, 7) for k in range(6 * i)]
px = np.array([0.0] + [r * np.sin(a) for r, a in rings])
py = np.array([0.0] + [r * np.cos(a) for r, a in rings])
lens = build(ROWS, ZEMAX_EPD)
lens.fields.add(y=39.4)
for w in (SPOT_WAVELENGTHS[0], SPOT_WAVELENGTHS[2]):
    lens.wavelengths.add(w)
edge = lens.trace_generic(0.0, 0.0, 0.0, 1.0, WAVELENGTH)
out["working_f_number"] = 1 / (2 * abs(value(edge.M)))
for angle in (0, 28, 39.4):
    chief = lens.trace_generic(0.0, angle / 39.4, 0.0, 0.0, SPOT_WAVELENGTHS[1])
    height = value(chief.y)
    if angle:
        out[f"image_height_{angle}"] = abs(height)
    distances = []
    for w in SPOT_WAVELENGTHS:
        rays = lens.trace_generic(0.0, angle / 39.4, px, py, w)
        distances.append(np.hypot(np.asarray(rays.x), np.asarray(rays.y) - height))
    distances = np.concatenate(distances) * 1000  # um
    out[f"spot_rms_{angle}"] = float(np.sqrt(np.mean(distances**2)))
    out[f"spot_max_{angle}"] = float(np.max(distances))
print(json.dumps(out))
