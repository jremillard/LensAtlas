"""US9201218B2/example-2: miniature camera lens, 5 elements, 4.42 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.42 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.17, None),  # 1: stop
    (1.3676, 0.53, (1.53391, 55.89)),
    (6.7342, 0.12, None),
    (-17.4646, 0.43, (1.63351, 23.63)),
    (13.9976, 0.52, None),  # 5
    (19.9486, 0.49, (1.53391, 55.89)),
    (10.1791, 0.45, None),
    (33.6301, 0.61, (1.63351, 23.63)),
    (7.115, 0.12, None),
    (1.8921, 0.49, (1.53391, 55.89)),  # 10
    (1.2625, 0.49, None),
    (INF, 0.14, (1.51633, 64.14)),
    (INF, 0.28, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-15.781042, -1.1634549e-01, 1.5238075e+00, -1.7620241e+00, -7.0534603e+00, 3.2515472e+01, -5.5968799e+01, 5.2393865e+01, -8.6655097e+01, 2.3385806e+02, -3.6262118e+02, 3.3834281e+02, -2.6523655e+02, 1.8512858e+02, -6.4809852e+01),
    3: (-82.815583, -7.7590865e-02, 4.5727321e-01, -1.6146745e+00, 4.5289264e-01, 5.411768e+00, 1.253011e+00, -3.8954857e+01, 4.2526874e+01, 5.0610809e+01, -1.0333322e+02, 8.7042123e+00, 6.3759061e+01, -2.6007955e+01, -3.5838575e+00),
    4: (-59.321446, 8.2667075e-02, -5.8012813e-01, 1.1884436e+00, -3.4685795e-01, -2.188029e+00, -6.2107966e-01, 1.1230891e+01, -1.2384158e+01, -4.7429424e+00, 2.0518819e+01, -2.2483798e+01, 1.8623386e+01, -1.1173869e+01, 2.8806833e+00),
    5: (-58.565895, 3.6328172e-02, -1.1259771e-01, 2.7600713e-01, -2.9158933e-01, 1.1612069e+00, -1.6606693e+00, -2.0603835e+00, 6.460598e+00, -1.6970361e-01, -6.8076913e+00, -1.2550737e+00, 7.1573807e+00, -5.026125e-01, -2.0234852e+00),
    6: (-31.706279, 2.7864078e-03, -3.8997717e-02, -3.4579209e-01, 5.5918355e-01, -3.0418895e-01, 2.7233069e-01, -2.7180815e-01, -1.1634981e+00, 1.5954013e+00, 9.1183973e-01, -1.8832308e+00, -1.1423269e-02, 8.6132506e-01, -2.9630266e-01),
    7: (-22.55318, 4.393581e-02, -3.6310448e-01, 7.4639183e-01, -8.0766045e-01, -1.2738526e+00, 4.5297906e+00, -4.5548596e+00, 1.2943236e+00, 3.7534718e-01, 3.4290301e-01, -6.1655721e-01, 1.4208489e-01, 6.0237036e-02, -2.1131694e-02),
    8: (-21.47035, 1.1247439e-01, -5.4117797e-01, 1.3945048e+00, -2.406174e+00, 2.1559181e+00, -1.3640853e+00, 1.0722859e+00, -6.9198024e-01, 6.9927847e-02, 3.1701971e-02, 1.767878e-01, -1.6140971e-01, 4.7374546e-02, -4.2790562e-03),
    9: (4.9193024, -6.520341e-02, 1.0819713e-01, -5.790677e-01, 1.4051863e+00, -2.1859348e+00, 1.9877857e+00, -9.9405734e-01, 2.2094601e-01, -2.3816021e-02, 5.4716074e-02, -5.192778e-02, 2.0984764e-02, -4.1376161e-03, 3.3301456e-04),
    10: (-11.867386, -6.1153087e-02, -3.5376775e-01, 1.8370931e-01, 7.8341392e-02, 1.3174842e-01, -3.305003e-01, 1.7297712e-01, 2.8720512e-03, -1.8615776e-02, -3.4233469e-03, 4.0015076e-03, -4.2756864e-04, -1.4600344e-04, 2.5791402e-05),
    11: (-7.2597679, 5.1949213e-02, -5.7257869e-01, 9.5566554e-01, -1.0415887e+00, 7.8589257e-01, -3.6018993e-01, 9.716537e-02, -3.9956159e-02, 3.2119018e-02, -1.4853474e-02, 3.1066876e-03, -1.4931643e-04, -3.8123457e-05, 4.035842e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9201218B2/example-2")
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
