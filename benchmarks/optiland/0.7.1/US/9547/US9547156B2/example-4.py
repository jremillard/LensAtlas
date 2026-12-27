"""US9547156B2/example-4: miniature camera lens, 5 elements, 3.95 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.95 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.2, None),  # 1: stop
    (1.4712, 0.73, (1.54488, 54.87)),
    (8.6666, 0.05, None),
    (-37.825, 0.28, (1.63351, 23.63)),
    (6.1461, 0.47, None),  # 5
    (-27.3017, 0.28, (1.61399, 25.48)),
    (12.7314, 0.26, None),
    (-3.2505, 0.71, (1.54488, 54.87)),
    (-0.8673, 0.29, None),
    (-6.5194, 0.33, (1.54488, 54.87)),  # 10
    (1.3376, 0.56, None),
    (INF, 0.31, (1.567, 37.8)),
    (INF, 0.52, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.17162398, -6.1724718e-02, 6.9677005e-01, -4.9034883e+00, 3.3760884e+01, -1.9351203e+02, 8.2142836e+02, -2.5139166e+03, 5.6019804e+03, -9.1746664e+03, 1.0988746e+04, -9.3794852e+03, 5.3948348e+03, -1.8677923e+03, 2.9293088e+02),
    3: (-1135.6121, -1.1623566e-01, 6.3647213e-01, -1.1403773e+00, -1.1947879e+00, 7.9122665e+00, -9.075836e+00, -4.134039e+00, 1.1149555e+01, -1.590892e+00, 1.0442194e+01, -4.0364655e+01, 4.3972311e+01, -1.932582e+01, 2.7559075e+00),
    4: (-945.05748, -6.7405731e-02, 7.3619349e-02, -2.1572169e-01, 8.6664344e+00, -7.7254171e+01, 3.6874329e+02, -1.1488228e+03, 2.5367293e+03, -4.1061314e+03, 4.8733651e+03, -4.1258231e+03, 2.3500591e+03, -8.0305791e+02, 1.2371822e+02),
    5: (-1.10081746, 5.4479962e-02, -4.3878153e-01, 2.0500557e+00, -4.17166e+00, 1.7835839e+00, 8.2872587e+00, -1.3691501e+01, 4.4168845e+00, 1.9082266e-02, 1.1383114e+01, -1.2289725e+01, -3.7172731e+00, 1.0236891e+01, -3.8280201e+00),
    6: (-3859050.4, -9.5629492e-02, 6.105781e-01, -3.549458e+00, 6.6634997e+00, -2.6990232e+00, -1.1830961e+01, 1.9242533e+01, -4.6266218e+00, -7.5492489e+00, -6.9919776e+00, 2.2451802e+01, -1.5603266e+01, 3.5799674e+00, 4.9052689e-02),
    7: (18.358218, 2.0280728e-02, -5.2495739e-01, 3.5550042e+00, -2.3091405e+01, 1.0249486e+02, -3.282954e+02, 7.7189648e+02, -1.3383425e+03, 1.7046276e+03, -1.5721436e+03, 1.0193759e+03, -4.3976704e+02, 1.1314507e+02, -1.3119397e+01),
    8: (-0.53785541, -6.2958302e-02, 1.3579304e-01, 5.6097808e-01, -6.240759e+00, 2.7327322e+01, -7.7706761e+01, 1.5926013e+02, -2.4088753e+02, 2.6873217e+02, -2.1866709e+02, 1.2681462e+02, -4.9961061e+01, 1.2028843e+01, -1.3350871e+00),
    9: (-1.20761913, 6.4329945e-03, 2.8202693e-01, -7.1533932e-01, 3.9360211e+00, -1.5806695e+01, 4.0202325e+01, -7.1160857e+01, 9.2219256e+01, -8.8379837e+01, 6.1746705e+01, -3.0420642e+01, 9.9672345e+00, -1.9426538e+00, 1.6999876e-01),
    10: (-3.1512776, -1.0234558e-01, 4.0371457e-01, -1.139965e+00, 2.9815697e+00, -6.7855635e+00, 1.1977574e+01, -1.5694399e+01, 1.4992106e+01, -1.0320218e+01, 5.0434955e+00, -1.7026103e+00, 3.7684296e-01, -4.91466e-02, 2.8608764e-03),
    11: (-1.0051591406, 1.7690686e-02, -8.6318452e-01, 1.5067108e+00, -1.950897e+00, 2.8088304e+00, -4.1550986e+00, 4.9292969e+00, -4.2717176e+00, 2.6559613e+00, -1.1739888e+00, 3.6091123e-01, -7.3490494e-02, 8.91717e-03, -4.8732466e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9547156B2/example-4")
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
