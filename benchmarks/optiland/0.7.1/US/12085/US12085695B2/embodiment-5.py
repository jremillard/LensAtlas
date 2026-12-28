"""US12085695B2/embodiment-5: miniature camera lens, 10 elements, 7.7 mm, f/1.72. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 7.7 / 1.72
HALF_FIELD = 39.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.785968, 0.405, (1.545, 56)),  # 1
    (4.686665, 0.606, None),
    (INF, -0.55, None),  # 3: stop
    (5.21727, 0.737, (1.544, 56)),
    (64.207101, 0.07, None),  # 5
    (63.472768, 0.28, (1.7, 17)),
    (11.190089, 0.312, None),
    (6.426084, 0.481, (1.544, 56)),
    (12.571418, -0.192, None),
    (INF, 0.662, None),  # 10
    (-6.564815, 0.28, (1.566, 37.4)),
    (-5.89182, 0.4, None),
    (-35.687835, 0.529, (1.66, 20.4)),
    (-22.320426, 0.1, None),
    (-32.318453, 0.309, (1.566, 37.4)),  # 15
    (17.672079, 0.286, None),
    (-9.760351, 0.621, (1.544, 56)),
    (-2.857642, 0.32, None),
    (196.61499, 0.8, (1.68, 18.2)),
    (14.20702, 0.88, None),  # 20
    (13.733809, 0.85, (1.535, 56.3)),
    (2.855777, 0.8, None),
    (INF, 0.42, (1.517, 64.2)),
    (INF, 0.3953, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-0.592143, -3.627667e-03, 7.078149e-04, -3.082606e-04, 9.1267e-05, -1.708061e-05, 1.048698e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.6892437, -1.220703e-02, 1.28451e-03, 8.890238e-04, -9.800013e-05, -2.119425e-05, 2.198858e-06, 1.997664e-08, 0.0, 0.0, 0.0, 0.0),
    4: (2.420242, -8.926584e-03, 2.962396e-04, 8.774004e-04, -3.729816e-05, -3.612934e-05, 4.022689e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.799877, 2.49754e-02, -2.563169e-02, 1.094321e-02, -2.443711e-03, 2.763995e-04, -1.190381e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (82.49136, 2.015699e-02, -2.900243e-02, 1.492674e-02, -3.866838e-03, 5.121164e-04, -2.728727e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-54.95077, 8.988537e-04, -1.139061e-02, 7.849162e-03, -2.413752e-03, 3.702358e-04, -2.20911e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-45.94177, 5.285122e-03, -1.153064e-02, 4.745631e-03, -1.281975e-03, 1.983856e-04, -1.275548e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-84.99176, -5.052828e-03, -5.153991e-03, 1.233826e-03, -3.041223e-04, 5.158576e-05, -3.430603e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (2.522757, -3.321248e-03, -1.35334e-03, -2.24489e-04, 6.763216e-04, -3.059503e-04, 5.449682e-05, -3.407601e-06, 0.0, 0.0, 0.0, 0.0),
    12: (1.440036, -2.172312e-03, -1.122126e-03, 8.12722e-04, 1.861435e-04, -1.8155e-04, 3.504723e-05, -2.198007e-06, 0.0, 0.0, 0.0, 0.0),
    13: (55.23191, -1.380578e-02, -5.778171e-04, -2.115958e-05, 2.160641e-04, -8.298909e-05, 1.014173e-05, -3.651152e-07, 0.0, 0.0, 0.0, 0.0),
    14: (39.81942, 7.532198e-03, -1.238503e-02, 5.074429e-03, -1.323569e-03, 2.106208e-04, -1.888979e-05, 7.397747e-07, 0.0, 0.0, 0.0, 0.0),
    15: (36.76339, 1.579028e-02, -2.018217e-02, 1.058872e-02, -3.206762e-03, 5.538779e-04, -5.105978e-05, 1.930927e-06, 0.0, 0.0, 0.0, 0.0),
    16: (39.36373, -3.660869e-03, -1.23192e-02, 6.969031e-03, -2.032723e-03, 3.253459e-04, -2.794971e-05, 1.005258e-06, 0.0, 0.0, 0.0, 0.0),
    17: (10.57795, 1.345984e-02, -9.728839e-03, 3.462963e-03, -7.633833e-04, 9.031053e-05, -4.833516e-06, 7.621313e-08, 0.0, 0.0, 0.0, 0.0),
    18: (-1.340872, 3.624345e-02, -2.194595e-02, 7.816569e-03, -1.664163e-03, 1.80304e-04, -2.208087e-06, -1.517224e-06, 1.39652e-07, -3.916003e-09, 0.0, 0.0),
    19: (-48.43634, 3.458124e-02, -2.50693e-02, 9.381907e-03, -2.556397e-03, 4.994223e-04, -6.69472e-05, 5.71464e-06, -2.725491e-07, 4.843231e-09, 4.784684e-11, 0.0),
    20: (-90.0, 1.680782e-02, -8.659431e-03, 1.841459e-03, -2.610537e-04, 2.795728e-05, -2.401984e-06, 1.596083e-07, -7.350217e-09, 2.005518e-10, -2.390396e-12, 0.0),
    21: (-0.09997663, -4.325222e-02, 1.172891e-02, -3.276202e-03, 6.321314e-04, -7.870869e-05, 6.57606e-06, -3.776245e-07, 1.479845e-08, -3.786164e-10, 5.692927e-12, -3.80711e-14),
    22: (-6.619517, -2.221039e-02, 5.645431e-03, -1.218254e-03, 1.839178e-04, -1.90335e-05, 1.355974e-06, -6.636712e-08, 2.189298e-09, -4.641442e-11, 5.694929e-13, -3.062417e-15),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 4,
    3: 6,
    4: 8,
    5: 11,
    6: 13,
    7: 15,
    8: 17,
    9: 19,
    10: 21,
}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12085695B2/embodiment-5")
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
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
