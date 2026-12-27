"""US9547156B2/example-2: miniature camera lens, 5 elements, 4.23 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.4958, 0.68, (1.54488, 54.87)),
    (64.7202, 0.05, None),
    (-41.6732, 0.28, (1.63351, 23.63)),
    (3.785, 0.47, None),  # 5
    (-36.6051, 0.28, (1.61399, 25.48)),
    (18.5116, 0.33, None),
    (-2.8966, 0.7, (1.54488, 54.87)),
    (-0.8705, 0.27, None),
    (-5.7915, 0.31, (1.54488, 54.87)),  # 10
    (1.3975, 0.56, None),
    (INF, 0.31, (1.567, 37.8)),
    (INF, 0.69, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.17584215, -6.658775e-02, 6.9805712e-01, -4.9062147e+00, 3.3754541e+01, -1.9351566e+02, 8.2142807e+02, -2.5139142e+03, 5.6019838e+03, -9.1746714e+03, 1.0988746e+04, -9.3795039e+03, 5.3948381e+03, -1.8678196e+03, 2.9296304e+02),
    3: (-2044.5254, -1.3575411e-01, 6.3149232e-01, -1.1305214e+00, -1.1793706e+00, 7.9241076e+00, -9.0729104e+00, -4.1397576e+00, 1.1137397e+01, -1.6061102e+00, 1.0426444e+01, -4.0362226e+01, 4.3994066e+01, -1.928717e+01, 2.7364952e+00),
    4: (-2859.4418, -4.7437356e-02, 8.1975024e-02, -2.1873602e-01, 8.6590541e+00, -7.7257895e+01, 3.6874691e+02, -1.1488107e+03, 2.5367426e+03, -4.1061193e+03, 4.8733705e+03, -4.1258333e+03, 2.3500247e+03, -8.0310035e+02, 1.2380336e+02),
    5: (-0.8284906, 4.6050563e-02, -4.4791677e-01, 2.0448757e+00, -4.1745229e+00, 1.7812023e+00, 8.2837771e+00, -1.3695138e+01, 4.4124799e+00, 1.623711e-02, 1.1384795e+01, -1.2278251e+01, -3.7074961e+00, 1.0247038e+01, -3.8623531e+00),
    6: (-11559969.0, -9.4395175e-02, 6.0770851e-01, -3.5520635e+00, 6.6618693e+00, -2.6968941e+00, -1.1828284e+01, 1.9246867e+01, -4.6215347e+00, -7.5446809e+00, -6.9890013e+00, 2.2453421e+01, -1.5606031e+01, 3.5790074e+00, 4.3652736e-02),
    7: (20.674514, 1.2684281e-02, -5.2714835e-01, 3.5565261e+00, -2.3089208e+01, 1.0249675e+02, -3.2829384e+02, 7.7189778e+02, -1.3383413e+03, 1.7046286e+03, -1.5721425e+03, 1.0193768e+03, -4.3976577e+02, 1.13146e+02, -1.3118643e+01),
    8: (-0.49534345, -6.7070893e-02, 1.3355929e-01, 5.5844406e-01, -6.2407365e+00, 2.7326728e+01, -7.7707243e+01, 1.592596e+02, -2.4088775e+02, 2.6873181e+02, -2.1866726e+02, 1.2681447e+02, -4.9961171e+01, 1.2028895e+01, -1.3350707e+00),
    9: (-1.2268419, 1.2844182e-02, 2.8773131e-01, -7.1362728e-01, 3.9349368e+00, -1.5808569e+01, 4.0201099e+01, -7.1161412e+01, 9.2219063e+01, -8.8379884e+01, 6.1746727e+01, -3.0420586e+01, 9.9672604e+00, -1.942629e+00, 1.7002275e-01),
    10: (-3.0884986, -1.0173925e-01, 4.044747e-01, -1.1395756e+00, 2.9815345e+00, -6.7856163e+00, 1.1977516e+01, -1.569434e+01, 1.4992099e+01, -1.0320218e+01, 5.0434979e+00, -1.7026118e+00, 3.7684226e-01, -4.9146617e-02, 2.8608039e-03),
    11: (-1.0074299637, 1.1540164e-02, -8.6436315e-01, 1.5072929e+00, -1.9510411e+00, 2.8087921e+00, -4.1551091e+00, 4.9292858e+00, -4.2717232e+00, 2.6559589e+00, -1.1739901e+00, 3.609117e-01, -7.3489825e-02, 8.9171088e-03, -4.8734495e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9547156B2/example-2")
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
