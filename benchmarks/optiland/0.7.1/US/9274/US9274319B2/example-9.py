"""US9274319B2/example-9: miniature camera lens, 5 elements, 3.769 mm, f/2.01. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.769 / 2.01

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.37836, 0.639, (1.54488, 54.87)),
    (26.20119, 0.116, None),
    (-2.48307, 0.263, (1.6335, 23.62)),
    (-12.30867, 0.249, None),  # 5
    (5.20297, 0.263, (1.6335, 23.62)),
    (8.41742, 0.367, None),
    (-1.98256, 0.527, (1.54488, 54.87)),
    (-1.13769, 0.463, None),
    (7.81265, 0.354, (1.54488, 54.87)),  # 10
    (1.38289, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.537, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.84811004, -1.6427892e-01, -1.9518618e-01, 9.2551567e+00, -4.1573852e+01, 8.8536864e+01, -1.0931517e+02, 1.0100776e+02, -1.1048279e+02, 1.278621e+02, -1.0135902e+02, 4.8273426e+01, -1.436552e+01, 2.5499221e+00),
    3: (8.1745677, -1.2777419e-01, 1.9518374e+00, -1.9169265e+01, 1.2123068e+02, -4.5743974e+02, 1.0315302e+03, -1.3095543e+03, 6.0833239e+02, 6.6215757e+02, -1.1820261e+03, 6.7497116e+02, -1.1755737e+02, -1.4336131e+01),
    4: (-4.2767628, 3.7156277e-01, 1.5497536e+00, -1.5409411e+01, 5.6456231e+01, -1.1600759e+02, 1.420915e+02, -7.9385193e+01, -6.2960025e+01, 1.3621444e+02, 3.0025047e+01, -2.6698695e+02, 2.4993994e+02, -7.5755921e+01),
    5: (7.9352602, 1.0458738e-01, 1.0328843e+00, -2.2034262e+00, 1.5449192e+00, -4.0887923e+00, 1.3191385e+01, -1.5601606e+01, 1.6250985e+01, -3.1317011e+01, 2.3367125e+01, 2.0225462e+01, -3.448007e+01, 1.2187977e+01),
    6: (2.2294049, -1.5856249e-01, 7.3831558e-01, -4.3346938e+00, 1.198261e+01, -1.9756832e+01, 1.8409505e+01, 1.094003e+01, -8.6112591e+01, 1.2351493e+02, 2.0048743e+01, -2.2605554e+02, 2.2074129e+02, -7.0329364e+01),
    7: (-11.00001, 1.0979453e-02, -3.016043e-01, 8.711963e-01, -4.9466423e+00, 1.6300286e+01, -2.6499697e+01, 1.6019777e+01, 1.165344e+01, -3.28224e+01, 4.1952075e+01, -3.9909107e+01, 2.3378985e+01, -5.8226623e+00),
    8: (0.3383869, -3.8625674e-01, 2.250769e+00, -5.8526525e+00, 5.515557e+00, 1.6708764e+01, -7.0279667e+01, 1.0808552e+02, -6.6688316e+01, -5.8015365e+00, 7.2521054e+00, 3.3149774e+01, -3.2892367e+01, 8.9410881e+00),
    9: (-1.22773386, 5.0564717e-01, -4.1327985e+00, 1.7093726e+01, -3.8275303e+01, 3.5504923e+01, 3.3618893e+01, -1.3574116e+02, 1.6853397e+02, -1.0526388e+02, 2.7758688e+01, 3.8129682e+00, -4.1031262e+00, 7.2222814e-01),
    10: (5.592354, -4.464698e-01, 1.5079196e-02, 6.58472e-01, -4.430118e-01, 4.8250846e-02, -6.8176479e-02, -1.0071284e-02, 1.1900655e-01, -2.4510163e-02, -6.041821e-02, 4.20786e-02, -1.0620013e-02, 9.6649492e-04),
    11: (-1.37900479, -7.2475815e-01, 6.8405182e-01, -2.680175e-01, 5.081174e-01, -9.6452859e-01, 7.6546097e-01, -2.1151064e-01, -6.9082624e-02, 5.7447664e-02, -2.6227852e-03, -8.2366497e-03, 2.9171736e-03, -3.2296344e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-9")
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
