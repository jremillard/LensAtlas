"""US9599791B2/example-2: miniature camera lens, 5 elements, 3.873 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.873 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.38523, 0.402, (1.54488, 54.87)),  # 1
    (78.20209, 0.03, None),
    (INF, 0.123, None),  # 3: stop
    (-2.8456, 0.201, (1.63351, 23.63)),
    (-647.01733, 0.349, None),  # 5
    (-399.82529, 0.415, (1.54468, 54.87)),
    (-14.82878, 0.41, None),
    (-3.71689, 0.933, (1.54488, 54.87)),
    (-1.08574, 0.538, None),
    (-2.33594, 0.205, (1.54488, 54.87)),  # 10
    (2.07912, 0.704, None),
    (INF, 0.221, (1.51633, 64.14)),
    (INF, 0.148, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    1: (-1.56989038, 1.6024195e-01, -5.7139834e-01, 2.1256196e+00, -3.929936e+00, 3.7207938e+00, -1.4046761e+00),
    2: (-4.7490908, 1.415556e-02, 1.9479007e-01, -1.0302837e+00, 2.3428763e+00, -2.4748994e+00, 9.7516168e-01),
    4: (-19.340017, 1.2210374e-01, -3.4912636e-01, 1.3567632e+00, -2.6825252e+00, 2.4770995e+00, -8.1187251e-01),
    5: (-10.9648431, 2.4607213e-01, -7.3472295e-01, 2.2044235e+00, -3.2341436e+00, 1.9603623e+00, -1.2898062e-01),
    6: (-0.83211666, -2.5353501e-01, -9.625125e-02, 3.3872388e-01, -7.0218712e-01, 4.2299704e-01, -8.3666042e-02),
    7: (1.1691855, -1.0567999e-01, -3.2645781e-01, 7.3213891e-01, -9.2383164e-01, 5.3052728e-01, -9.383052e-02),
    8: (8.5292769, 1.0468312e-01, -7.0940791e-01, 1.9236509e+00, -2.5402383e+00, 1.6686923e+00, -4.3268064e-01),
    9: (-1.00004210439, 1.5888689e-01, -1.3462654e-01, 2.3782569e-01, -3.8795888e-01, 3.0093923e-01, -8.5165832e-02),
    10: (-4.3569942, -7.3412083e-06, 7.4678412e-02, -2.0829489e-01, 1.6060268e-01, -5.3465095e-02, 7.6412862e-03),
    11: (-9.2184324, -1.8642261e-01, 2.8003792e-01, -2.6255676e-01, 1.4735754e-01, -4.7054717e-02, 6.5915996e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9599791B2/example-2")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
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
