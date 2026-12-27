"""US9709775B2/example-1: miniature camera lens, 6 elements, 3.054 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1  # not given in the patent
EPD = 3.054 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.0, 3.054, None),  # 1: stop
    (1.48851, 0.481, (1.54492, 55.89)),
    (3.39432, 0.189, None),
    (2.39108, 0.262, (1.63351, 23.63)),
    (1.67779, 0.178, None),  # 5
    (5.64713, 0.395, (1.54492, 55.89)),
    (8.54563, 0.169, None),
    (-14.70415, 0.4, (1.54492, 55.89)),
    (-0.83298, 0.1, None),
    (-2.22716, 0.325, (1.63351, 23.63)),  # 10
    (-2.42944, 0.112, None),
    (-32.65383, 0.275, (1.54492, 55.89)),
    (0.92208, 0.4, None),
    (INF, 0.145, (1.51633, 64.14)),
    (INF, 0.499, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    2: (-1.62346485, -1.2307959e-02, 9.3315008e-02, -1.4942742e-01, 3.7131897e-01, -4.8596469e-01, 3.2008593e-01, -1.9990218e-01, 8.4168591e-02),
    3: (-3.6172858, -1.078895e-02, -2.2417532e-01, 4.6279801e-01, -1.2045159e+00, 9.7831456e-01, 3.3120997e-01, -8.8537235e-01, 3.1378939e-01),
    4: (5.811485, 4.2859127e-02, -8.8181817e-01, 1.6328721e+00, -3.8535568e+00, 4.0760826e+00, -2.6512212e+00, 1.6578776e+00, -4.1656627e-01),
    5: (-28.665192, 6.6559934e-02, -8.376063e-02, 2.3719014e+00, -1.0628656e+01, 1.9908455e+01, -2.0436752e+01, 1.1635578e+01, -2.8502725e+00),
    6: (2.9389929, -3.4157587e-02, 2.7037317e-01, -1.7483469e+00, 3.7590628e+00, -1.0881619e+00, -5.6019946e+00, 6.9320804e+00, -2.5052533e+00),
    7: (32.248187, -7.4744334e-02, 4.2071241e-01, -3.0741293e+00, 7.434463e+00, -1.0532994e+01, 9.160032e+00, -4.5468708e+00, 1.0192941e+00),
    8: (-9.6027486, 1.826802e-02, -1.2878481e-01, 3.8218464e-01, -6.4630278e-01, 4.7290273e-01, -1.225034e-01, -1.3122944e-01, 7.892589e-02),
    9: (-3.6910056, 1.5052835e-01, -4.2518864e-02, -5.5875708e-01, 2.062496e+00, -3.4304983e+00, 3.4178769e+00, -1.8533026e+00, 4.0172121e-01),
    10: (-6.5998956, 2.5756464e-01, 7.018663e-02, -3.8390564e-01, -1.9775822e-03, 1.4513416e-01, -4.8811676e-03, 1.5207812e-02, -1.8986309e-02),
    11: (-15.125479, 1.5894913e-01, -7.1988189e-02, -1.1788154e-01, 6.3492697e-02, 2.737163e-03, 4.5987453e-03, -3.0755726e-03, -1.6257539e-04),
    12: (8.0340852, -6.7808646e-02, -2.5437722e-01, 3.3050373e-01, -7.9359956e-02, -5.6320755e-02, 3.6818926e-02, -6.3771971e-03, 4.91056e-05),
    13: (-5.9846651, -1.3179047e-01, -8.1475897e-02, 2.5315519e-01, -2.198215e-01, 6.2033406e-02, 2.4349267e-02, -2.0390224e-02, 3.7795065e-03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9709775B2/example-1")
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
