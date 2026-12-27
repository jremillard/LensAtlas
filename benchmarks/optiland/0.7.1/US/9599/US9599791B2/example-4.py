"""US9599791B2/example-4: miniature camera lens, 5 elements, 3.843 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 3.843 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.40487, 0.5, (1.54488, 54.87)),  # 1
    (10.64452, 0.042, None),
    (INF, 0.155, None),  # 3: stop
    (-4.05967, 0.265, (1.63351, 23.63)),
    (-25.00949, 0.446, None),  # 5
    (-24.63832, 0.374, (1.54488, 54.87)),
    (-5.74843, 0.294, None),
    (-2.11713, 0.757, (1.54488, 54.87)),
    (-0.95977, 0.436, None),
    (-1.5307, 0.265, (1.535, 56.3)),  # 10
    (2.71738, 0.516, None),
    (INF, 0.221, (1.51633, 64.14)),
    (INF, 0.224, None),
]

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    1: (-4.75808, 2.4676693e-01, -5.7779345e-01, 2.3965663e+00, -4.8746537e+00, 4.556933e+00, -1.6294026e+00),
    2: (-4.799522, -2.3501158e-03, 1.6685314e-01, -1.28038e+00, 2.8342783e+00, -2.6778318e+00, 9.2847769e-01),
    4: (-17.577209, 4.6757849e-02, -3.9904248e-01, 2.0015108e+00, -4.4439699e+00, 5.0320797e+00, -2.2394281e+00),
    5: (48.358284, 8.0754528e-02, -1.1426275e-01, 1.1423935e+00, -2.9521539e+00, 3.655131e+00, -1.6668081e+00),
    6: (-2.2558562, 9.6517286e-02, -1.1374725e+00, 1.9318996e+00, -1.1635376e+00, -4.0223493e-01, 5.0215195e-01),
    7: (-6.1741624, 1.536716e-02, -6.6291823e-01, 9.9473283e-01, -7.3743815e-01, 2.4841946e-01, -2.1350083e-02),
    8: (2.3294331, 9.1614728e-02, -9.1730629e-01, 2.0405352e+00, -2.3699382e+00, 1.6349665e+00, -4.8336805e-01),
    9: (-2.9000003, -1.0889964e-01, -8.7164491e-02, 2.957076e-01, -3.5649351e-01, 2.8163009e-01, -9.2747862e-02),
    10: (-6.7559693, -3.1006858e-02, 1.0290361e-01, -2.3500704e-01, 1.6803121e-01, -4.8558591e-02, 5.4963344e-03),
    11: (-12.497464, -1.1899721e-01, 2.1097949e-01, -2.4828746e-01, 1.5330832e-01, -4.8572159e-02, 6.2074606e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9599791B2/example-4")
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
