"""US12809137B2/example-15: zoom lens, 12 elements, 12.32 to 23.9 mm, f/5.15 to 6.71. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7

POSITIONS = {  # focal length, F-number, d6, d17, d19, d22
    1: (12.32, 5.15, 18.7, 1.42, 8.0, 11.01),
    2: (17.42, 5.78, 8.48, 1.17, 11.09, 13.15),
    3: (23.9, 6.71, 2.32, 1.64, 11.4, 18.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 6.2841854e-05, -8.8224365e-08, 1.4707419e-09, 0.0),
    4: (0.0, -7.3787961e-05, 7.2201427e-08, -1.8400991e-09, 1.5314617e-11),
    5: (0.0, -1.3794522e-04, -6.4957653e-07, -6.472746e-10, -3.9113094e-11),
    6: (0.0, -1.2667846e-04, -5.5173294e-07, -3.3088719e-09, 5.6679484e-12),
    8: (0.0, -9.6088192e-05, -2.2402146e-07, 7.5748695e-08, -2.0123997e-09),
    9: (0.0, -3.287239e-05, -6.8967354e-07, 1.5022311e-07, -5.0288045e-09),
    17: (0.0, 6.2296419e-05, 5.5167392e-07, -4.9347515e-09, 1.9541e-10),
}  # fmt: skip


def rows(d6, d17, d19, d22):
    """Surfaces 1 to 22: radius, thickness, (index, Abbe number)."""
    return [
        (77.0103, 1.0, (1.48749, 70.24)),  # 1
        (12.5109, 4.792, None),
        (73.9593, 1.3596, (1.53409, 55.87)),
        (10.7314, 5.808, None),
        (23.8312, 3.1314, (1.66121, 20.35)),  # 5
        (58.912, d6, None),
        (INF, 0.7, None),  # 7: stop
        (-155.8595, 2.7969, (1.53409, 55.87)),
        (-17.0033, 5.7694, None),
        (816.0146, 2.5099, (1.43875, 94.66)),  # 10
        (-10.1445, 0.45, (1.72916, 54.68)),
        (31.271, 0.05, None),
        (10.5952, 3.9759, (1.48749, 70.24)),
        (-20.3428, 2.0656, None),
        (63.8046, 5.7597, (1.60311, 60.64)),  # 15
        (-6.6391, 0.5, (1.883, 39.22)),
        (-14.964, d17, None),
        (24.4068, 0.5486, (1.755, 52.32)),
        (15.6287, d19, None),
        (-28.5535, 3.9999, (1.95906, 17.47)),  # 20
        (-16.4197, 1.01, (1.883, 39.22)),
        (-121.0649, d22, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-15")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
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
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = value(lens.paraxial.f2())
    out[f"bf_{position}"] = paraxial_focus(lens)
print(json.dumps(out))
