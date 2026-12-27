"""US12809140B2/example-26: zoom lens, 19 elements, 50.46 to 133.05 mm, f/2.89. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 21

POSITIONS = {  # focal length, F-number, d5, d12, d17, d20
    1: (50.46, 2.89, 2.5573, 15.354, 2.9898, 34.0138),
    2: (90.28, 2.9, 24.2027, 9.5645, 8.2158, 12.9319),
    3: (133.05, 2.89, 33.7469, 2.9676, 15.2104, 2.99),
}

ASPHERES = {  # surface: K, A3, A4, ... A20
    22: (0.0, 7.3233157e-20, -3.1039909e-06, -2.4600057e-06, 9.0739484e-07, -1.0974739e-07, -2.0909958e-08, 5.775626e-09, 1.3340493e-10, -1.3216144e-10, 4.0260508e-12, 1.5662444e-12, -8.8105649e-14, -1.0181982e-14, 7.3161385e-16, 3.4635228e-17, -2.8670235e-18, -4.8316979e-20, 4.3787536e-21),
    23: (0.0, 6.2771277e-20, 1.7658353e-05, -1.6594973e-06, 6.3235322e-07, -1.0108407e-07, -8.4280094e-09, 3.7411649e-09, -3.0343575e-12, -8.1159462e-11, 3.3610099e-12, 9.8209026e-13, -6.2900874e-14, -6.6791496e-15, 5.2629832e-16, 2.4034046e-17, -2.1617937e-18, -3.5651024e-20, 3.5228083e-21),
    32: (0.0, 0.0, -1.641381e-04, 4.2467432e-05, -4.7697645e-06, -1.870657e-06, 5.6831181e-07, 1.4998242e-08, -1.975326e-08, 9.2620784e-10, 3.3570665e-10, -2.901519e-11, -2.8626847e-12, 3.5959587e-13, 9.3169611e-15, -2.1070782e-15, 1.7107663e-17, 4.8200835e-18, -1.3248879e-19),
    33: (0.0, -9.1376381e-20, -1.5672789e-04, 3.8086772e-05, -4.4330117e-06, -1.0302214e-06, 2.3991365e-07, 3.2369664e-08, -8.2412809e-09, -7.9207089e-10, 1.874789e-10, 1.1669363e-11, -2.6052336e-12, -9.7736687e-14, 2.0860884e-14, 4.3176843e-16, -8.7285418e-17, -7.842728e-19, 1.4540169e-19),
}  # fmt: skip


def rows(d5, d12, d17, d20):
    """Surfaces 1 to 35: radius, thickness, (index, Abbe number)."""
    return [
        (77.8737, 1.9476, (1.883, 40.8)),  # 1
        (55.4905, 8.3269, (1.437, 95.1)),
        (-1072.4266, 0.2615, None),
        (57.5353, 5.6492, (1.437, 95.1)),
        (225.8764, d5, None),  # 5
        (247.3277, 2.5719, (1.437, 95.1)),
        (-201.1779, 2.4013, None),
        (-1328.2787, 1.0148, (1.59282, 68.62)),
        (18.3338, 2.7845, (1.85478, 24.8)),
        (25.9273, 4.051, None),  # 10
        (-61.679, 0.7523, (1.83481, 42.74)),
        (88.3998, d12, None),
        (46.2386, 3.2144, (1.95906, 17.47)),
        (-1550.8674, 0.1, None),
        (85.8649, 0.9625, (1.95906, 17.47)),  # 15
        (24.0279, 7.3914, (1.497, 81.61)),
        (-48.1394, d17, None),
        (-38.5925, 0.889, (1.497, 81.61)),
        (36.5125, 2.3527, (2.001, 29.13)),
        (81.8796, d20, None),  # 20
        (INF, 1.3, None),  # 21: stop
        (22.8804, 4.5525, (1.61881, 63.85)),
        (-347.3699, 0.0998, None),
        (47.1935, 0.8242, (1.90366, 31.31)),
        (16.328, 6.978, (1.59282, 68.62)),  # 25
        (-45.3011, 1.9998, None),
        (593.2773, 1.9764, (2.00272, 19.32)),
        (-60.0013, 0.6994, (1.8515, 40.78)),
        (22.5909, 12.1231, None),
        (36.0808, 4.48, (1.59551, 39.24)),  # 30
        (-33.3084, 1.5001, None),
        (50.2352, 1.0631, (1.72903, 54.04)),
        (14.1488, 25.299, None),
        (INF, 2.85, (1.51633, 64.14)),
        (INF, 1.0144, None),  # 35
    ]


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd):
    lens = Optic("US12809140B2/example-26")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = paraxial_focus(lens) + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
print(json.dumps(out))
