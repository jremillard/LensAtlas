"""US9557531B2/example-5: miniature camera lens, 6 elements, 4.126 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.126 / 2.05

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.35, None),  # 1: stop
    (1.54477, 0.643, (1.544, 55.9)),
    (7.78451, 0.199, None),
    (-60.2222, 0.207, (1.64, 23.3)),
    (3.68532, 0.311, None),  # 5
    (3.96121, 0.516, (1.544, 55.9)),
    (49.41029, 0.434, None),
    (-1.99473, 0.347, (1.544, 55.9)),
    (-1.21969, 0.206, None),
    (-5.89726, 0.443, (1.64, 23.3)),  # 10
    (100.40489, 0.157, None),
    (1.53351, 0.263, (1.535, 56.3)),
    (0.94119, 0.632, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.262, None),  # 15
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.2481871, 2.4908812e-03, 0.0, -9.9916356e-02, 0.0, 2.5246838e-01, 0.0, -3.7628419e-01, 0.0, 2.7966812e-01, 0.0, -9.0221761e-02, 0.0, 0.0),
    3: (-89.999485, -7.4502631e-02, 0.0, 1.5494162e-01, 0.0, -2.9061309e-01, 0.0, 3.7432741e-01, 0.0, -2.8757777e-01, 0.0, 8.2232128e-02, 0.0, 0.0),
    4: (-107477.09, -2.7328174e-01, 0.0, 9.266425e-01, 0.0, -1.6230977e+00, 0.0, 1.9744466e+00, 0.0, -1.485839e+00, 0.0, 4.8636638e-01, 0.0, 0.0),
    5: (0.0, -1.9065496e-01, 0.0, 6.9855942e-01, 0.0, -8.1146297e-01, 0.0, 7.1220815e-01, 0.0, -4.9832031e-01, 0.0, 1.9770562e-01, 0.0, 0.0),
    6: (-2.8741261, -1.8967466e-01, 0.0, 2.5729488e-01, 0.0, -4.9650611e-01, 0.0, 6.8375357e-01, 0.0, -5.4235403e-01, 0.0, 1.6527449e-01, 0.0, 0.0),
    7: (0.0, -1.2524909e-01, 0.0, -1.1763138e-02, 0.0, 4.8023947e-03, 0.0, 5.4052408e-03, 0.0, -7.8572102e-03, 0.0, 0.0, 0.0, 0.0),
    8: (-1.023131142, -3.3844839e-02, 0.0, -1.159615e-01, 0.0, -6.3049479e-03, 0.0, 2.3720306e-01, 0.0, -1.6103956e-01, 0.0, 3.0836065e-02, 0.0, 0.0),
    9: (-0.68395835, 9.8940786e-02, 0.0, -1.6260113e-01, 0.0, 1.0898603e-01, 0.0, 2.4814881e-02, 0.0, -1.9546337e-02, 0.0, 3.1474758e-05, 0.0, 0.0),
    10: (15.780227, 1.7256663e-01, -9.1005805e-02, -3.1111447e+00, 1.1980515e+01, -2.0891028e+01, 1.7808064e+01, -3.6394634e+00, -4.856016e+00, 7.7503662e-01, 4.837096e+00, -4.3794117e+00, 1.5664405e+00, -2.1061438e-01),
    11: (0.0, -7.5264498e-01, 2.6034149e+00, -5.5215954e+00, 7.4618875e+00, -6.1755293e+00, 2.9452798e+00, -1.2111672e+00, 1.057062e+00, -6.1087705e-01, -4.9868201e-02, 2.1088759e-01, -8.6390919e-02, 1.1632466e-02),
    12: (-2.90431, -3.0086086e+00, 1.0093402e+01, -2.0742635e+01, 2.7442024e+01, -2.0555639e+01, 3.9058319e+00, 6.611269e+00, -5.1892614e+00, 4.5585152e-01, 1.1116007e+00, -6.0638701e-01, 1.3319867e-01, -1.1358565e-02),
    13: (-4.25107, -1.5166048e+00, 4.1924144e+00, -5.9015266e+00, 4.6608391e+00, -1.7851387e+00, -5.8880972e-02, 3.3972419e-01, -1.0577007e-01, -5.5183755e-03, 7.0235462e-03, 2.9748867e-04, -5.6219452e-04, 7.2780601e-05),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9557531B2/example-5")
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
