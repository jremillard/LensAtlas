"""US10162154B2/embodiment-6: miniature camera lens, 5 elements, 3.937 mm, f/1.9. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.937 / 1.9

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.01, None),  # 1: stop
    (2.943308796, 0.684, (1.515, 56.55)),
    (-54.3690473, 0.0, None),
    (INF, 0.312, None),
    (13.64121844, 0.254, (1.642, 22.46)),  # 5
    (3.485148297, 0.166, None),
    (4.492662171, 0.524, (1.545, 55.96)),
    (11.60369713, 0.504, None),
    (-42.0228643, 0.783, (1.545, 55.96)),
    (-1.258466854, 0.24, None),  # 10
    (3.501550057, 0.5, (1.515, 56.55)),
    (0.869098609, 0.619, None),
    (INF, 0.42, (1.517, 64.13)),
    (INF, 0.58, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-13.25311, 5.35274e-02, -7.790081e-02, 9.650706e-02, -1.226943e-01, 8.103805e-02, -2.300234e-02, -1.402131e-03, 5.170214e-05),
    3: (26.49606, -6.96872e-02, 1.523584e-02, -7.941314e-02, 1.029933e-01, -8.118393e-02, 3.451376e-02, -6.851495e-03, 0.0),
    5: (-89.99811, -1.488606e-01, 6.560838e-02, -1.543685e-01, 2.057979e-01, -1.523388e-01, 5.797725e-02, -8.970342e-03, 0.0),
    6: (-41.55974, -2.329743e-02, -7.915519e-03, -5.33323e-02, 1.14314e-01, -1.032457e-01, 4.243503e-02, -6.600565e-03, 0.0),
    7: (-13.85065, -5.176936e-02, 1.02074e-01, -1.501083e-01, 1.536913e-01, -9.370095e-02, 2.946778e-02, -3.590825e-03, 0.0),
    8: (-90.0, -4.350984e-02, -4.315566e-03, 2.556405e-02, -4.438523e-02, 3.829399e-02, -1.600865e-02, 2.63709e-03, 0.0),
    9: (10.64203, 7.027566e-03, -2.839677e-03, 1.083292e-03, -9.914815e-03, 7.15033e-03, -2.394235e-03, 2.528301e-04, 0.0),
    10: (-3.793017, -2.376833e-02, 4.451361e-02, -4.222163e-02, 2.775776e-02, -1.1373e-02, 2.420599e-03, -2.00275e-04, 0.0),
    11: (-89.99961, -6.328211e-02, 6.218299e-03, 4.975373e-04, 4.355232e-04, -1.85149e-04, 2.310632e-05, -9.677654e-07, 0.0),
    12: (-4.176891, -5.411147e-02, 1.744665e-02, -4.287968e-03, 7.087056e-04, -7.556891e-05, 4.629482e-06, -1.232801e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US10162154B2/embodiment-6")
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
