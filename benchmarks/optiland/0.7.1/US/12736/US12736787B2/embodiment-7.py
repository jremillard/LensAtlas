"""US12736787B2/embodiment-7: wide-angle lens, 7 elements, 3.606 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
OBJECT_DISTANCE = 470.0
STOP = 5
EPD = 3.606 / 2.05
HALF_FIELD = 72.8721

ROWS = [  # radius, thickness, (index, Abbe number)
    (28.02998952, 0.9, (1.5928, 68.525)),  # 1
    (2.7, 1.504, None),
    (13.42518839, 1.018, (1.6709, 19.2331)),
    (-15.05868197, 0.709, None),
    (INF, 0.085, None),  # 5: stop
    (90.74509483, 1.369, (1.544, 55.9604)),
    (-2.69909875, 0.05, None),
    (-28.70662635, 0.9, (1.6709, 19.2331)),
    (4.05335899, 0.372, None),
    (6.28940682, 1.6, (1.544, 55.9604)),  # 10
    (-23.59976942, 0.19, None),
    (-5.49608098, 1.94, (1.544, 55.9604)),
    (-2.0130616, 0.05, None),
    (2.59321823, 0.927, (1.6709, 19.2331)),
    (1.54000851, 1.416, None),  # 15
    (INF, 0.71, (1.5168, 64.16)),
    (INF, 1.26, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (22.59202, -1.88211e-04, -9.534877e-04, 9.000339e-04, -6.231098e-04, 2.59297e-04, -6.73423e-05, 1.059837e-05, -9.386349e-07, 3.693029e-08),
    4: (-335.256, -9.622054e-03, 7.342028e-03, -5.190808e-03, 2.625815e-03, -8.761436e-04, 1.72635e-04, -1.586541e-05, -8.71081e-08, 9.236612e-08),
    6: (500.0, 4.086035e-04, -2.761185e-02, 8.863669e-02, -1.850517e-01, 2.338246e-01, -1.838747e-01, 8.781362e-02, -2.33409e-02, 2.648287e-03),
    7: (-1.222152, -2.159014e-02, 2.978133e-02, -3.882373e-02, 3.200523e-02, -1.921503e-02, 8.041299e-03, -2.186962e-03, 3.421854e-04, -2.329418e-05),
    8: (-334.4033, -3.826789e-02, 3.145796e-02, -3.021233e-02, 2.144994e-02, -1.106535e-02, 3.994615e-03, -9.391749e-04, 1.277782e-04, -7.579147e-06),
    9: (-9.415301, -1.214272e-02, 2.51084e-03, 1.007788e-03, -1.170846e-03, 4.954232e-04, -1.172748e-04, 1.62499e-05, -1.2243e-06, 3.835484e-08),
    10: (-51.8114, 1.967508e-02, -1.40002e-02, 6.070823e-03, -1.818848e-03, 3.569066e-04, -4.431409e-05, 3.39474e-06, -1.483985e-07, 2.859622e-09),
    11: (-25.62688, 6.172522e-03, -1.784254e-03, -5.870555e-04, 2.6745e-04, -5.288972e-05, 7.205846e-06, -6.830429e-07, 3.797772e-08, -8.722633e-10),
    12: (-27.26551, 4.440505e-04, -5.998072e-04, 3.19951e-04, -2.844582e-04, 1.137784e-04, -2.175645e-05, 2.206743e-06, -1.163283e-07, 2.533187e-09),
    13: (-3.79185, -1.491778e-02, 3.010057e-03, -4.331511e-04, 3.20956e-05, 5.761528e-06, -1.459778e-06, 1.250002e-07, -5.022342e-09, 8.381742e-11),
    14: (-3.728048, -5.307591e-03, 6.572887e-04, -2.502505e-05, -1.086761e-05, 1.937033e-06, -1.650937e-07, 8.214907e-09, -2.214099e-10, 2.432856e-12),
    15: (-3.614187, -4.839922e-03, 5.501468e-04, -3.843422e-05, -4.169631e-06, 8.953217e-07, -6.813504e-08, 2.72498e-09, -5.591395e-11, 4.475012e-13),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, distance=INF, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12736787B2/embodiment-7")
    lens.surfaces.add(index=0, thickness=distance)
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": value(lens.paraxial.f2())}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
