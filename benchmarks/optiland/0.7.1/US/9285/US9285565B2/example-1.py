"""US9285565B2/example-1: miniature camera lens, 5 elements, 3.675 mm, f/1.97. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.675 / 1.97

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.675, None),  # 1: stop
    (1.41681, 0.635, (1.54488, 54.87)),
    (-11.47268, 0.092, None),
    (-1.93472, 0.25, (1.6335, 23.62)),
    (-5.0497, 0.329, None),  # 5
    (11.23599, 0.256, (1.6335, 23.62)),
    (8.62391, 0.375, None),
    (-1.94929, 0.526, (1.54488, 54.87)),
    (-1.06514, 0.44, None),
    (7.60547, 0.36, (1.54488, 54.87)),  # 10
    (1.26695, 0.408, None),
    (INF, 0.21, (1.51633, 64.14)),
    (INF, 0.444, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.87105569, 1.2429721e-02, -5.3180321e-01, 5.3608206e+00, -2.167814e+01, 4.5123982e+01, -4.491862e+01, 8.805049e+00, 1.1242997e+01, 7.1012577e+00, -2.3198975e+00, -3.0771705e+01, 3.1808884e+01, -9.2637817e+00),
    3: (7.4749965, 1.4583356e+00, -2.6516591e+01, 2.0418122e+02, -8.3096699e+02, 1.9033743e+03, -2.238336e+03, 4.2447823e+02, 2.1331416e+03, -2.0286833e+03, -5.9766259e+02, 2.0648539e+03, -1.2825339e+03, 2.731679e+02),
    4: (-3.5055816, 3.5096341e-01, 7.2375378e-01, -1.8117673e+00, -9.4826795e+00, 4.2881728e+01, -5.1420909e+01, -2.5723307e+01, 8.8296729e+01, 1.2821005e-01, -9.0661392e+01, 2.2215523e+01, 5.0453895e+01, -2.5750911e+01),
    5: (9.000009, 3.0597926e-01, 7.5071172e-01, -3.2360632e+00, 5.341712e+00, -3.4129099e+00, -9.1553054e+00, 3.4017893e+01, -4.879182e+01, 3.2584399e+01, -1.2284536e+01, 1.597909e+01, -1.9249611e+01, 7.3784642e+00),
    6: (-0.0247848, 7.214578e-02, -4.6739413e-01, -3.792461e+00, 2.6083504e+01, -7.1024784e+01, 9.1586424e+01, -5.100686e+01, 6.8931737e+01, -2.8375369e+02, 5.2051801e+02, -4.804348e+02, 2.2848196e+02, -4.5572793e+01),
    7: (9.000009, 9.5980273e-02, -9.5039335e-01, 2.1597449e+00, -4.0699733e+00, 1.8759975e+01, -7.321956e+01, 1.414668e+02, -1.2173839e+02, 1.1125021e+01, 4.2153315e+01, 1.3092013e+00, -2.8375519e+01, 1.117485e+01),
    8: (0.1916314, -1.6633238e+00, 2.6107246e+01, -1.6371643e+02, 5.3978047e+02, -9.4888977e+02, 6.5434208e+02, 4.9216968e+02, -9.9948396e+02, -2.6021425e+02, 1.7976758e+03, -1.7817193e+03, 7.7847671e+02, -1.3284871e+02),
    9: (-1.24803472, 2.6755652e-01, -1.410685e+00, 6.0245465e+00, -1.4755054e+01, 1.9289311e+01, -1.2210429e+01, 3.8383846e+00, -5.0000422e+00, 6.6613741e+00, -2.1909797e+00, -1.2421215e+00, 9.1050824e-01, -1.4449981e-01),
    10: (4.5770328, -2.5203159e-01, 1.1408962e-01, -1.8570955e-01, 6.7226661e-01, -9.3926217e-01, 5.9883482e-01, -1.6683334e-01, 4.425034e-02, -6.8895801e-02, 6.2861001e-02, -2.9393405e-02, 7.2296738e-03, -7.420329e-04),
    11: (-1.31275741, -5.7059189e-01, 3.7665796e-01, 3.9887646e-01, -8.494576e-01, 5.9121765e-01, -1.0332806e-01, -1.1345221e-01, 7.0823929e-02, -2.936455e-04, -1.3346152e-02, 5.1493192e-03, -7.4002343e-04, 2.8533669e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9285565B2/example-1")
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
