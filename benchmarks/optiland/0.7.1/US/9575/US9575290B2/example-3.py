"""US9575290B2/example-3: miniature camera lens, 5 elements, 3.864 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.864 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.26288, 0.548, (1.54488, 54.87)),  # 1
    (13.20388, 0.02, None),
    (INF, 0.059, None),  # 3: stop
    (-5.47913, 0.238, (1.63351, 23.63)),
    (6.54576, 0.254, None),  # 5
    (2.84194, 0.254, (1.63351, 23.63)),
    (3.50056, 0.529, None),
    (-5.83669, 0.452, (1.63351, 23.63)),
    (-11.14438, 0.269, None),
    (1.5159, 0.556, (1.54488, 54.87)),  # 10
    (1.15185, 0.523, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.288, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    1: (-1.2702193, -8.0664666e-03, 3.9029948e-02, -6.055577e-01, 9.9017623e+00, -4.3818227e+01, 5.6047973e+01, 1.2623525e+02, -4.5048008e+02, 2.5703326e+02, 7.2294581e+02, -1.352301e+03, 8.3599727e+02, -1.1624008e+02, -4.4907797e+01, 0.0, 0.0, 0.0),
    2: (3.7299332, -2.0748427e-03, -3.0193222e-01, 1.499656e+00, -4.9629697e-01, -2.8513402e+01, 1.0796327e+02, -1.2875333e+02, -2.3198738e+01, 9.383746e+01, -8.3015805e+01, 7.8355706e+02, -1.8628321e+03, 1.6776135e+03, -5.3839816e+02, 0.0, 0.0, 0.0),
    4: (-11.959541, -5.2568148e-03, -6.1124314e-03, -2.3875783e+00, 2.0924135e+01, -7.8913381e+01, 1.307221e+02, 3.4946046e+01, -4.2741936e+02, 3.7985605e+02, 2.8326135e+02, -1.8047306e+02, -9.9504875e+02, 1.3201389e+03, -4.8662025e+02, 0.0, 0.0, 0.0),
    5: (14.305363, -2.1050737e-02, 6.5137211e-01, -9.3212881e+00, 6.0312951e+01, -1.9520808e+02, 2.1365186e+02, 5.6106344e+02, -1.9269144e+03, 6.497602e+02, 5.8588415e+03, -1.2252424e+04, 1.0937007e+04, -4.5991147e+03, 6.9992993e+02, 0.0, 0.0, 0.0),
    6: (-9.0795172, -1.0712694e-02, -1.9901348e-01, -3.1068543e-01, -5.7133767e+00, 7.538849e+01, -3.8441669e+02, 9.6831284e+02, -8.9291594e+02, -1.4413697e+03, 5.3286083e+03, -6.9367262e+03, 4.6035893e+03, -1.4611546e+03, 1.4625479e+02, 0.0, 0.0, 0.0),
    7: (5.866804, -1.9245571e-03, -1.9759656e-01, -8.5890189e-01, 4.801398e+00, -1.3025802e+01, 1.9701445e+01, -2.095124e+01, 2.150393e+01, -9.659116e+00, -1.8288416e+01, 1.9379455e+01, 1.1421768e+01, -2.0552851e+01, 6.5902431e+00, 0.0, 0.0, 0.0),
    8: (-17.537596, 8.1344303e-03, 2.1755664e-01, -1.7719184e-01, -5.1481218e+00, 2.0496788e+01, -3.3014237e+01, 2.0230119e+01, 5.9219024e+00, -1.4413792e+01, 9.0908253e+00, -6.9263953e+00, 4.7173804e+00, -9.3710285e-01, -1.8574254e-01, 0.0, 0.0, 0.0),
    9: (-14.152043, 2.2317963e-02, -7.3095724e-01, 2.6796142e+00, -7.6188608e+00, 1.5897503e+01, -2.0040299e+01, 1.0751588e+01, 5.5934361e+00, -1.2699723e+01, 7.8527547e+00, -1.5654722e+00, -4.4086111e-01, 2.4594967e-01, -2.8675493e-02, 0.0, 0.0, 0.0),
    10: (-10.0759936, -9.3304439e-04, -3.8857748e-01, 2.6073899e-02, 5.3393146e-01, -3.9850954e-01, -6.571456e-02, 1.2796644e-01, 2.7290586e-02, -3.4030956e-02, -4.4227799e-03, -3.6310351e-03, 7.8404748e-03, -1.1197463e-03, -7.097591e-04, -7.1133388e-05, 1.529476e-04, -2.59733e-05),
    11: (-5.5317892, -1.0836589e-03, -1.9905927e-01, -9.9694356e-03, 2.6433807e-01, -1.8299641e-01, -2.3302742e-02, 6.1536874e-02, -1.0054012e-02, -5.5515526e-03, -1.0271455e-03, 1.822256e-03, -5.0066402e-04, 4.0414578e-04, -2.5932683e-04, 3.0435411e-05, 1.77606e-05, -4.0818e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9575290B2/example-3")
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
