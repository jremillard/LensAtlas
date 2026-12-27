"""US9274319B2/example-8: miniature camera lens, 5 elements, 3.742 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.742 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.262, None),  # 1: stop
    (1.42075, 0.635, (1.54488, 54.87)),
    (-12.41332, 0.099, None),
    (-2.39412, 0.263, (1.6335, 23.62)),
    (69.33297, 0.236, None),  # 5
    (4.65396, 0.264, (1.6335, 23.62)),
    (6.65762, 0.354, None),
    (-2.01009, 0.511, (1.54488, 54.87)),
    (-1.0228, 0.445, None),
    (-26.20072, 0.327, (1.54488, 54.87)),  # 10
    (1.71938, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.641, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.88006406, 7.6263416e-02, 1.2094509e+00, -1.634714e+01, 7.4088634e+01, -1.4809496e+02, 7.7207762e+01, 1.9298188e+02, -3.0105786e+02, -2.6596222e+01, 3.7059343e+02, -3.1037887e+02, 8.9826583e+01, -3.5043586e+00),
    3: (-4.6555446, -3.6217322e-01, 1.3834455e+01, -1.901746e+02, 1.3973043e+03, -6.1638304e+03, 1.7476541e+04, -3.2956821e+04, 4.1559976e+04, -3.4075628e+04, 1.656718e+04, -3.3936201e+03, -5.1806665e+02, 2.8364429e+02),
    4: (-6.0488052, 2.0343823e-01, 1.5164165e+00, -2.7231259e+00, -9.5745201e+00, 3.1184209e+01, -1.2413989e+01, -5.1985105e+01, 6.5374186e+01, -1.2566531e+01, -2.2241519e+00, -2.1739023e+01, 1.8705158e+01, -3.5890969e+00),
    5: (9.000009, 1.6240499e-01, 1.1624678e+00, -2.7776204e+00, -1.0350687e-01, 4.979598e+00, 2.2441804e+00, -1.4090479e+01, 5.7520686e+00, 4.4527221e+00, 1.7397532e+00, 5.337236e+00, -1.6979772e+01, 8.3184671e+00),
    6: (-7.3864636, -3.4245539e-01, 1.8291615e+00, -6.1351381e+00, 1.6105829e+01, -5.6127342e+01, 1.5063962e+02, -1.9560685e+02, -7.2595928e+00, 3.3631252e+02, -3.4922615e+02, 3.7787087e+01, 1.3138073e+02, -5.9757425e+01),
    7: (9.000009, 2.375541e-02, -4.0948243e-01, -4.5645039e-01, 4.9617266e+00, -9.5759012e+00, 4.1449188e+00, 4.3561551e+00, 2.7096732e+00, -2.1092691e+01, 3.6090355e+01, -4.0454083e+01, 2.7129762e+01, -7.5675472e+00),
    8: (0.4639713, -9.4082941e-02, -7.4305415e-01, 1.4039826e+01, -7.8811508e+01, 2.3549884e+02, -4.082495e+02, 3.8290924e+02, -9.7413669e+01, -1.6274391e+02, 1.5396797e+02, -2.1143393e+01, -2.6698987e+01, 9.5152966e+00),
    9: (-1.66969478, 2.6762681e-01, -1.8979566e+00, 7.1152661e+00, -1.649127e+01, 2.2176629e+01, -1.3593636e+01, -1.5236261e+00, 4.821028e+00, 1.8846698e+00, -4.1837709e+00, 1.3709078e+00, 2.019776e-01, -1.2169776e-01),
    10: (-8.826699, -3.4935867e-01, 1.4374094e-01, 3.954041e-01, -3.6751312e-01, 6.7366712e-03, 3.8210552e-02, -8.0794e-03, 8.1019027e-02, -7.6421242e-02, 1.5931851e-02, 6.6628782e-03, -3.3398307e-03, 3.9740851e-04),
    11: (-0.920385737, -5.9651557e-01, 4.5832144e-01, 2.0912982e-01, -4.5067483e-01, 1.368962e-01, 1.0223419e-01, -7.498896e-02, -6.2729741e-04, 1.6507326e-02, -6.3078063e-03, 4.401287e-04, 2.5172166e-04, -4.7922106e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9274319B2/example-8")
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
