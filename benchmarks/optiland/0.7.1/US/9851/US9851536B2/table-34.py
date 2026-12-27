"""US9851536B2/table-34: miniature camera lens, 7 elements, 6.765 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 6.765 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.971861976, 0.704, (1.543, 56.5)),  # 1
    (8.198255892, 0.329, None),
    (INF, 0.026, None),  # 3: stop
    (5.77169029, 0.3, (1.65, 21.4)),
    (4.713442648, 0.215, None),  # 5
    (94.59884361, 0.616, (1.543, 56.5)),
    (-6.447953968, 0.557, None),
    (-8.179862942, 0.829, (1.565, 58)),
    (-5.411402961, 0.433, None),
    (-2.026486659, 0.924, (1.65, 21.4)),  # 10
    (-2.467389187, 0.312, None),
    (5.633670908, 1.253, (1.543, 56.5)),
    (-33.15343005, 1.113, None),
    (-5.076660311, 0.722, (1.607, 26.6)),
    (8.230543784, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.205, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.5195598, 2.356299e-03, 6.485149e-04, 1.170764e-04, 3.039274e-05, 6.643196e-07, -2.883111e-06, 1.624359e-06),
    2: (-11.28183, 2.397565e-03, 1.229684e-03, 2.918717e-04, -1.491091e-04, -4.266383e-05, 9.237416e-05, -2.281995e-05),
    4: (-19.43087, -1.680699e-02, -2.729378e-03, -2.459869e-04, 5.676525e-04, -7.384056e-05, -1.409057e-05, -1.202828e-05),
    5: (0.3467668, -2.54678e-02, -3.13659e-03, 1.932658e-03, -1.058044e-03, 1.268094e-04, 4.839477e-05, 3.364385e-06),
    6: (-50.0, -7.060172e-03, -2.003546e-03, -2.237902e-03, 1.435439e-04, 4.255759e-04, -2.015694e-04, 1.861152e-05),
    7: (13.3872, -1.007863e-02, -1.218487e-03, 7.543922e-04, -7.35586e-04, 2.634268e-04, 2.011329e-05, -3.268269e-06),
    8: (17.61403, -2.35521e-02, -9.78553e-04, -1.852033e-04, -1.348843e-04, -1.53998e-05, 1.121679e-05, 5.139585e-06),
    9: (4.494834, -1.496778e-02, -1.207485e-03, -1.928552e-04, -7.621215e-05, 1.195672e-05, -8.617708e-07, 2.229654e-07),
    10: (-0.259936, 2.840014e-02, -5.261084e-03, 1.084879e-03, -9.710755e-05, 1.741965e-05, 7.804099e-08, -1.196294e-08),
    11: (-0.5817157, 1.192087e-02, -2.232665e-03, 5.252541e-04, -4.639259e-05, 3.509831e-06, -1.504508e-07, -2.297951e-09),
    12: (-1.432572, -1.085707e-02, 1.702507e-03, -2.142161e-04, 1.25152e-05, -3.63277e-07, 6.38822e-09, -7.540487e-11),
    13: (37.80652, -8.701398e-03, 2.912311e-03, -3.841236e-04, 2.474808e-05, -8.486325e-07, 1.487244e-08, -1.059054e-10),
    14: (-0.03317069, -5.652365e-03, 1.558055e-03, -1.631492e-04, 9.896558e-06, -3.366865e-07, 5.983719e-09, -4.339767e-11),
    15: (-5.648669, -5.333227e-03, 4.182781e-04, -2.906249e-05, 1.305194e-06, -3.626114e-08, 5.528456e-10, -3.536156e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851536B2/table-34")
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
print(json.dumps(out))
