"""US12809137B2/example-10: zoom lens, 10 elements, 12.86 to 24.05 mm, f/5.15 to 6.64. Optiland
0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9

POSITIONS = {  # focal length, F-number, d6, d15, d17, d19
    1: (12.86, 5.15, 21.7, 3.58, 4.9, 18.88),
    2: (18.19, 6.0, 10.32, 5.49, 11.76, 14.61),
    3: (24.05, 6.64, 1.27, 9.03, 10.94, 14.29),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 5.0921846e-05, 4.3327815e-07, -1.0017594e-08, 4.4859494e-11),
    4: (0.0, 1.3240384e-05, 5.552452e-07, -1.4917513e-08, -1.2182318e-10),
    5: (0.0, -1.3351261e-04, -9.6003628e-07, -3.1246901e-09, 1.0283004e-10),
    6: (0.0, -1.2424635e-04, -4.5058342e-07, 4.6203345e-09, 1.050572e-11),
    7: (0.0, -2.57773e-04, -2.6113718e-06, -2.5110334e-08, -3.700471e-09),
    8: (0.0, -2.1547724e-04, -1.6646947e-06, -6.2767732e-08, -1.9842423e-09),
    14: (0.0, 2.2894507e-05, -2.427152e-06, -1.1525576e-07, 1.2049261e-08),
    15: (0.0, 2.0034505e-04, -2.8651768e-06, -1.1327398e-07, 1.2568097e-08),
}  # fmt: skip


def rows(d6, d15, d17, d19):
    """Surfaces 1 to 19: radius, thickness, (index, Abbe number)."""
    return [
        (34.6204, 0.9999, (1.48749, 70.24)),  # 1
        (12.5001, 4.6865, None),
        (29.3939, 1.177, (1.53409, 55.87)),
        (9.92, 8.0358, None),
        (-26.4469, 3.4807, (1.66121, 20.35)),  # 5
        (-29.2948, d6, None),
        (-110.5349, 1.6024, (1.53409, 55.87)),
        (-16.5423, 8.7802, None),
        (INF, 1.336, None),  # 9: stop
        (11.6956, 3.2887, (1.43875, 94.66)),  # 10
        (-6.6643, 0.4944, (1.883, 39.22)),
        (19.7261, 2.8563, (1.62004, 36.26)),
        (-7.8036, 1.6138, None),
        (37.7165, 0.7502, (1.43875, 94.66)),
        (55.8885, d15, None),  # 15
        (74.2464, 0.4959, (1.8515, 40.78)),
        (14.4958, d17, None),
        (-28.6513, 1.4378, (1.48749, 70.24)),
        (-23.6233, d19, None),
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809137B2/example-10")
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
