"""US9664880B2/example-4: miniature camera lens, 5 elements, 4.133 mm, f/2.16. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.133 / 2.16

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.53957, 0.729, (1.54488, 54.87)),
    (-7.99072, 0.047, None),
    (-93.50848, 0.274, (1.63351, 23.63)),
    (2.40393, 0.471, None),  # 5
    (56.2963, 0.276, (1.63351, 23.63)),
    (48.12868, 0.299, None),
    (-2.45974, 0.684, (1.54488, 54.87)),
    (-1.26525, 0.29, None),
    (1.46117, 0.304, (1.54488, 54.87)),  # 10
    (0.81285, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.632, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.2447817, 1.4568586e-01, -3.4625009e+00, 3.5077423e+01, -2.2439302e+02, 9.8694786e+02, -3.0961294e+03, 7.076357e+03, -1.1895538e+04, 1.4623944e+04, -1.2810043e+04, 7.5612434e+03, -2.6866557e+03, 4.324622e+02),
    3: (-8.646902, -1.9247788e-02, 6.3507591e-01, -3.6652973e+00, 9.5617207e+00, -9.1478385e+00, -5.3736544e+00, 1.3460583e+01, -2.5597489e+00, 1.3277581e+01, -5.4195847e+01, 6.1989595e+01, -2.7794421e+01, 3.8136791e+00),
    4: (-342923.85, -1.3641053e-01, 4.5679862e-02, 9.8393728e+00, -9.0160738e+01, 4.4151338e+02, -1.4138232e+03, 3.2057861e+03, -5.32371e+03, 6.4839335e+03, -5.6366115e+03, 3.2958054e+03, -1.1544512e+03, 1.8202052e+02),
    5: (1.9557428, -1.5228966e-01, 7.620629e-01, -1.9448044e+00, 6.5099652e-01, 7.9588837e+00, -1.513413e+01, 6.7904759e+00, 3.6205614e-01, 1.1731765e+01, -1.4975426e+01, -2.5972218e+00, 9.9507639e+00, -3.3012781e+00),
    6: (-1061301.4, 2.2910942e-01, -3.1058805e+00, 8.4490761e+00, -7.8024371e+00, -8.9203264e+00, 2.2916572e+01, -7.388342e+00, -8.8866213e+00, -1.186029e+01, 3.3551473e+01, -2.1183262e+01, 3.2663373e+00, 5.0944063e-01),
    7: (1834.9144, -5.2106468e-01, 3.8460986e+00, -2.5924451e+01, 1.192524e+02, -3.9340542e+02, 9.4990107e+02, -1.6905174e+03, 2.2102027e+03, -2.0922956e+03, 1.392231e+03, -6.162751e+02, 1.6280676e+02, -1.9459652e+01),
    8: (-8.7979516, -1.5498721e-01, 1.090334e+00, -7.53627e+00, 3.1963385e+01, -9.3127879e+01, 1.9618377e+02, -3.0445938e+02, 3.4848759e+02, -2.910634e+02, 1.732611e+02, -7.0006447e+01, 1.7264673e+01, -1.9622068e+00),
    9: (-3.2607115, -3.0419152e-01, -8.4534199e-03, 4.1324851e+00, -1.8543773e+01, 4.826255e+01, -8.7545505e+01, 1.1651796e+02, -1.146267e+02, 8.2163635e+01, -4.1541277e+01, 1.3970422e+01, -2.7894998e+00, 2.4853258e-01),
    10: (-17.738035, -1.1862716e-01, -9.1938974e-01, 3.433904e+00, -7.9799109e+00, 1.4356482e+01, -1.9322473e+01, 1.8942706e+01, -1.3378651e+01, 6.7106307e+00, -2.3250339e+00, 5.2827322e-01, -7.0913405e-02, 4.2818804e-03),
    11: (-3.3742284, -8.0053529e-01, 1.5532119e+00, -2.1589058e+00, 3.2715091e+00, -4.9859184e+00, 6.0674743e+00, -5.3966234e+00, 3.443854e+00, -1.5622117e+00, 4.9288989e-01, -1.0300664e-01, 1.2828875e-02, -7.2033837e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9664880B2/example-4")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
