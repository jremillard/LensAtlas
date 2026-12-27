"""US9739978B2/example-2: miniature camera lens, 6 elements, 4.39 mm, f/2.19. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.39 / 2.19

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.14946, None),  # 1: stop
    (1.8949, 0.64597, (1.54488, 54.867)),
    (-57.13044, 0.08601, None),
    (5.24273, 0.21751, (1.6335, 21.3)),
    (2.10809, 0.51182, None),  # 5
    (9.37174, 0.40499, (1.54488, 54.867)),
    (22.19569, 0.58865, None),
    (-8.87784, 0.48596, (1.54488, 54.867)),
    (-1.515, 0.09558, None),
    (-3.90057, 0.25393, (1.6335, 24.5)),  # 10
    (-3.80807, 0.30206, None),
    (-168.1754, 0.39461, (1.54488, 54.867)),
    (1.40186, 0.47831, None),
    (INF, 0.25111, (1.51633, 64.141)),
    (INF, 0.48548, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A14
    2: (0.0597458, -2.0578464e-02, -3.872921e-01, 4.0501638e+00, -1.7002169e+01, 3.8313719e+01, -4.850503e+01, 2.9856908e+01, 7.5843899e-01, -1.3294032e+01, 7.6312717e+00, -1.431401e+00),
    3: (-782.79743, -1.4812662e-01, 1.999542e-01, -3.3847e-01, 1.4339857e+00, -2.1241648e+00, -2.4381804e+00, 1.3070545e+01, -2.092676e+01, 1.7546786e+01, -7.7517603e+00, 1.4260495e+00),
    4: (-50.636467, -1.982699e-01, -1.6407815e-01, 1.9045117e+00, -4.1723969e+00, 5.6552864e+00, -3.8156472e+00, -3.4205051e+00, 1.0843833e+01, -1.0861891e+01, 5.2366512e+00, -1.0205064e+00),
    5: (-8.3497047, -7.7190262e-02, -9.2988261e-02, 1.3994223e+00, -3.3171274e+00, 1.7360708e+00, 1.2934747e+01, -4.1618081e+01, 6.0805289e+01, -4.9009876e+01, 2.1097811e+01, -3.8006109e+00),
    6: (35.544385, -2.0051112e-01, 4.531152e-01, -1.4485601e+00, 2.9827537e+00, -4.6153062e+00, 5.377799e+00, -3.3542165e+00, -1.3469471e+00, 4.3660898e+00, -3.1556928e+00, 8.1168295e-01),
    7: (-17.861924, -1.5099467e-01, 8.0940408e-01, -4.1041845e+00, 8.4413349e+00, -1.0204407e+00, -3.1703834e+01, 7.2936934e+01, -8.2974615e+01, 5.3893168e+01, -1.9150652e+01, 2.9065436e+00),
    8: (13.037521, -9.7225235e-02, 1.3699451e+00, -6.3834316e+00, 1.5747714e+01, -2.2267214e+01, 1.6680111e+01, -2.745133e+00, -6.094016e+00, 5.4912048e+00, -1.9691209e+00, 2.7153074e-01),
    9: (-0.57039308, -6.1902621e-02, 8.5442947e-01, -2.4348584e+00, 4.3779019e+00, -5.0759714e+00, 3.4146255e+00, -7.8543074e-01, -5.6774901e-01, 4.9735205e-01, -1.4816678e-01, 1.617988e-02),
    10: (-3.9393358, -4.4842935e-02, 2.1722061e-01, -3.3455355e-01, 4.4158702e-01, -8.6130268e-01, 1.2263245e+00, -1.0155751e+00, 4.9735456e-01, -1.4373562e-01, 2.2782568e-02, -1.5324661e-03),
    11: (-0.937709439, 8.5181656e-02, -5.4095567e-02, 3.6979936e-02, -1.0233445e-01, -1.4030541e-03, 1.7298428e-01, -1.798988e-01, 8.7164557e-02, -2.3232539e-02, 3.3272981e-03, -2.0236088e-04),
    12: (-5.939211, -1.5867926e-01, 1.1929943e-01, -1.4922541e-01, 2.1602752e-01, -1.7966536e-01, 7.6600436e-02, -4.6657258e-03, -1.0940218e-02, 5.046608e-03, -9.3459294e-04, 6.5313765e-05),
    13: (-6.1388526, -1.6307553e-01, 1.6345332e-01, -1.5279856e-01, 1.8096131e-01, -1.5708172e-01, 7.7755035e-02, -1.6572247e-02, -2.3693009e-03, 2.1850737e-03, -4.6498347e-04, 3.4704303e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9739978B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
