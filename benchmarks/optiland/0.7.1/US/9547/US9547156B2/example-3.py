"""US9547156B2/example-3: miniature camera lens, 5 elements, 3.53 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.53 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.16, None),  # 1: stop
    (1.4092, 0.66, (1.54488, 54.87)),
    (7.0909, 0.05, None),
    (-38.9984, 0.28, (1.63351, 23.63)),
    (8.5932, 0.47, None),  # 5
    (-43.2321, 0.3, (1.61399, 25.48)),
    (14.3556, 0.26, None),
    (-3.1327, 0.7, (1.54488, 54.87)),
    (-0.8657, 0.34, None),
    (-6.3828, 0.31, (1.54488, 54.87)),  # 10
    (1.2051, 0.56, None),
    (INF, 0.31, (1.567, 37.8)),
    (INF, 0.17, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.23291706, -4.5297707e-02, 5.930536e-01, -4.6724684e+00, 3.3724346e+01, -1.9391161e+02, 8.2137447e+02, -2.5133305e+03, 5.6019934e+03, -9.1744616e+03, 1.0988397e+04, -9.3802073e+03, 5.3951511e+03, -1.8687739e+03, 2.9436909e+02),
    3: (-805.41805, -5.3875933e-02, 4.7507243e-01, -1.3445347e+00, -1.1045262e+00, 7.7931485e+00, -9.2001517e+00, -3.3555084e+00, 1.1839021e+01, -1.0908568e+00, 9.231051e+00, -4.1313384e+01, 4.5196322e+01, -1.9561531e+01, 6.216884e-01),
    4: (-140.69518, -4.6006564e-03, -1.7884366e-01, -1.3313958e-01, 8.622887e+00, -7.7283859e+01, 3.6888036e+02, -1.1481567e+03, 2.5365506e+03, -4.1056076e+03, 4.8738345e+03, -4.1273067e+03, 2.3498393e+03, -8.0151522e+02, 1.208087e+02),
    5: (16.67844, 4.2324922e-02, -4.0459104e-01, 2.0586417e+00, -4.1839327e+00, 1.6289163e+00, 8.8568053e+00, -1.2822497e+01, 3.5736488e+00, -1.4574203e+00, 8.243992e+00, -6.5244491e+00, -7.7218028e-01, 8.7602563e+00, -7.4566846e+00),
    6: (-8537681.8, -8.5854094e-02, 4.8562623e-01, -3.0844302e+00, 6.0226739e+00, -2.3918231e+00, -1.1744966e+01, 1.9298442e+01, -4.7843033e+00, -7.4449975e+00, -7.2803649e+00, 2.2378059e+01, -1.5455952e+01, 3.5649682e+00, 2.4190658e-01),
    7: (9.174525, 2.4956231e-02, -5.1816986e-01, 3.5388749e+00, -2.3028204e+01, 1.0251293e+02, -3.2829943e+02, 7.7184737e+02, -1.3383447e+03, 1.704637e+03, -1.5721463e+03, 1.0193813e+03, -4.3976475e+02, 1.13142e+02, -1.3126075e+01),
    8: (-0.51969588, -3.9613274e-02, 9.0684975e-02, 5.7781689e-01, -6.2589889e+00, 2.7316079e+01, -7.7703089e+01, 1.5926686e+02, -2.4088817e+02, 2.6873382e+02, -2.1866553e+02, 1.2681513e+02, -4.9961119e+01, 1.2028482e+01, -1.3353758e+00),
    9: (-1.23433538, -7.9521974e-03, 3.3238711e-01, -8.4761263e-01, 3.9967369e+00, -1.5823263e+01, 4.0195073e+01, -7.1161659e+01, 9.2207085e+01, -8.8387119e+01, 6.1756077e+01, -3.0419153e+01, 9.9649118e+00, -1.9378202e+00, 1.6842977e-01),
    10: (-2.1229552, -7.0579936e-02, 3.4713904e-01, -1.1503475e+00, 2.9760918e+00, -6.78662e+00, 1.1977711e+01, -1.5694431e+01, 1.4992375e+01, -1.0320166e+01, 5.0439708e+00, -1.7025135e+00, 3.7683646e-01, -4.9161092e-02, 2.8366378e-03),
    11: (-1.014069733, 3.5910537e-02, -8.99557e-01, 1.5109128e+00, -1.9467024e+00, 2.8093373e+00, -4.1562461e+00, 4.92943e+00, -4.2718051e+00, 2.6559319e+00, -1.1739699e+00, 3.6092409e-01, -7.3490102e-02, 8.9165533e-03, -4.8780267e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9547156B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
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
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(WAVELENGTH, is_primary=True)


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
print(json.dumps(out))
