"""US9851536B2/table-9: miniature camera lens, 7 elements, 9.562 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 9.562 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (4.458622634, 0.877, (1.565, 58)),  # 1
    (31.92259502, 0.132, None),
    (INF, 0.486, None),  # 3: stop
    (6.321588325, 0.319, (1.65, 21.4)),
    (4.144642961, 0.676, None),  # 5
    (-20.59925719, 1.649, (1.565, 58)),
    (-9.125206377, 0.182, None),
    (10.94722522, 0.393, (1.565, 58)),
    (25.31040695, 1.394, None),
    (-2.265382263, 0.494, (1.65, 21.4)),  # 10
    (-2.968628844, 0.057, None),
    (6.501396026, 1.324, (1.583, 30.2)),
    (-17.85062529, 0.997, None),
    (-5.581859792, 1.393, (1.583, 30.2)),
    (10.55945401, 1.0, None),  # 15
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-6.769918, 9.837048e-03, -1.028091e-03, 1.947168e-04, -3.693735e-05, 7.032633e-06, -8.14009e-07, 3.109772e-08),
    2: (-6.188364, -2.04228e-03, 5.748931e-04, -4.338855e-05, -3.916043e-05, 2.055394e-05, -4.306716e-06, 3.274301e-07),
    4: (-50.0, 2.51737e-03, -8.151008e-03, 4.869132e-03, -1.644482e-03, 3.29015e-04, -3.573085e-05, 1.573251e-06),
    5: (-4.610981, -1.235437e-02, 2.639372e-03, -7.497695e-05, -8.622551e-05, 1.925433e-05, -1.506259e-06, 1.805685e-08),
    6: (36.19848, -1.138829e-03, -3.002219e-04, -2.687398e-04, 1.058477e-04, -1.927678e-05, 3.547277e-07, 1.612013e-07),
    7: (7.237748, -4.713368e-03, -8.957672e-04, 7.039258e-04, -2.523668e-04, 4.735523e-05, -4.606171e-06, 1.832176e-07),
    8: (-6.435971, -5.984906e-03, -2.51648e-03, 1.292396e-03, -3.632848e-04, 5.736779e-05, -4.64264e-06, 1.469521e-07),
    9: (-50.0, -9.357064e-04, -3.040558e-03, 1.151924e-03, -2.760117e-04, 3.872468e-05, -2.791092e-06, 7.822557e-08),
    10: (-1.126207, 4.514442e-02, -1.80969e-02, 4.843654e-03, -8.632331e-04, 9.340766e-05, -5.377363e-06, 1.250015e-07),
    11: (-0.6621843, 2.856261e-02, -1.00924e-02, 2.419435e-03, -3.794917e-04, 3.615582e-05, -1.828714e-06, 3.741685e-08),
    12: (-8.901952, -1.273411e-02, 3.050361e-03, -5.107229e-04, 4.934688e-05, -3.223107e-06, 1.292612e-07, -2.293268e-09),
    13: (11.37843, -6.416628e-03, 2.448657e-03, -3.344984e-04, 2.168603e-05, -7.308963e-07, 1.260641e-08, -9.118725e-11),
    14: (-0.05654885, -5.280222e-03, 1.523583e-03, -1.838859e-04, 1.33766e-05, -5.527811e-07, 1.203841e-08, -1.078366e-10),
    15: (-0.6181232, -5.381431e-03, 4.360113e-04, -3.472939e-05, 1.755233e-06, -5.23369e-08, 8.353595e-10, -5.527053e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9851536B2/table-9")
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
