"""US9235200B2/example-2: miniature camera lens, 6 elements, 2.816 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.816 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (2.50979, 0.283, (1.63351, 23.63)),  # 1
    (2.2856, 0.145, None),
    (INF, 0.07, None),  # 3: stop
    (2.77972, 0.432, (1.54492, 55.89)),
    (-2.6635, 0.463, None),  # 5
    (-1.52436, 0.279, (1.63351, 23.63)),
    (58.41343, 0.07, None),
    (-8.02802, 0.455, (1.54492, 55.89)),
    (-2.56893, 0.07, None),
    (19.85376, 0.716, (1.54492, 55.89)),  # 10
    (-1.08324, 0.089, None),
    (1.44363, 0.406, (1.54492, 55.89)),
    (0.61236, 0.6, None),
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.388, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-0.65763216, 4.7955256e-03, -2.4378386e-02, 2.2607401e-01, -4.7324126e-01, 1.9299721e-01, 5.8364712e-01, -9.3484693e-01, 3.9708459e-01),
    2: (-5.6185006, 1.1176244e-02, 1.3109307e-02, 7.5273471e-01, -9.4859337e-01, -3.708805e+00, 1.5109182e+01, -2.0672208e+01, 1.0574733e+01),
    4: (-14.234387, -2.1956937e-02, 2.8445023e-01, -6.3017335e-01, 1.0297195e+00, -4.5054723e-01, -1.5054665e+00, 2.138131e+00, -9.1341271e-01),
    5: (-0.67458573, 8.5144448e-04, -1.8308269e-01, -2.7061386e-03, 9.684915e-02, -2.19069e-01, -7.2526701e-01, 1.7128359e+00, -1.1977206e+00),
    6: (-6.0499368, -6.2236975e-02, -7.6818916e-01, 7.4329403e-01, -1.3873223e+00, 5.4151265e-01, 3.8217159e+00, -5.9512881e+00, 2.7145766e+00),
    7: (-45.439362, -8.2784753e-02, -1.0152364e+00, 1.8283647e+00, -1.3795404e+00, 5.5628169e-01, -1.7899172e-01, 2.2183639e-01, -1.5912357e-01),
    8: (22.060852, -1.2064487e-01, -2.426483e-01, -3.5517199e-01, 3.1373127e+00, -3.9807663e+00, 9.4764224e-01, 1.13062e+00, -5.6550129e-01),
    9: (-11.425306, -1.8633609e-01, 1.1021112e-01, -9.3255137e-01, 1.8609904e+00, -8.4121443e-01, -3.2098683e-01, -3.5620722e-02, 1.982882e-01),
    10: (-11.988052, -1.1799638e-01, -1.2326347e-01, -5.0151872e-02, 2.8171551e-01, -8.4151524e-03, -1.3735066e-01, -5.3131096e-02, 6.0620174e-02),
    11: (-2.5484252, -3.3273226e-01, 7.610808e-01, -7.8888196e-01, 1.6632064e-01, 1.602451e-01, -7.4227688e-03, -4.2807336e-02, 7.3680579e-03),
    12: (-4.4522178, -3.3019415e-01, 4.6009784e-02, -6.0976993e-02, 2.2945714e-01, -1.7848173e-01, 6.1173122e-02, -1.0003878e-02, 6.3581497e-04),
    13: (-3.3210494, 2.9029131e-02, -3.8177116e-01, 3.8371564e-01, -1.351006e-01, -1.6901303e-02, 2.752715e-02, -7.8636367e-03, 7.6244112e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9235200B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
