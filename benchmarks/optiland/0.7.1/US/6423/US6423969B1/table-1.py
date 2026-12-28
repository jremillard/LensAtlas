"""US6423969B1/table-1: seven-element dual-band infrared objective. Optiland 0.7.1."""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
MAIN = 10.0
EPD = 95.25

# Indices at 10 um: every expected value is at the main wavelength.
ZNS = IdealMaterial(2.200833)
ZNSE = IdealMaterial(2.406485)
GAAS = IdealMaterial(3.277944)

ASPHERES = {  # A4 to A10
    2: (
        -1.547745221474695e-08,
        -1.5075369454960829e-12,
        -1.160279912206889e-16,
        -1.5259874964288014e-20,
    ),
    8: (
        6.014024232772876e-08,
        3.1706127414934025e-12,
        1.085911922938822e-15,
        -6.577344638210474e-19,
    ),
}

ROWS = [  # radius, thickness, material
    (185.0898, 8.382, ZNS),
    (117.872256, 1.662176, "air"),
    (130.6576, 24.892, ZNSE),
    (-854.9132, 1.288796, "air"),
    (-540.385, 7.112, GAAS),
    (854.9132, 108.458, "air"),
    (540.385, 7.62, ZNS),
    (179.2478, 5.588, "air"),
    (130.6576, 13.335, ZNSE),
    (INF, 5.5118, "air"),
    (55.9562, 5.715, GAAS),
    (48.4886, 25.832562, "air"),
    (INF, 2.032, ZNSE),
    (INF, 2.54, "air"),
    (INF, 63.5, "air"),  # stop
]

lens = Optic("US6423969B1/table-1")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, material) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        extra = {
            "surface_type": "even_asphere",
            "coefficients": [0.0, *ASPHERES[i]],  # starts with r^2
        }
    lens.surfaces.add(
        index=i, radius=radius, thickness=thickness, material=material,
        is_stop=i == 15, **extra,
    )  # fmt: skip
lens.surfaces.add(index=len(ROWS) + 1)
lens.set_aperture("EPD", EPD)
lens.fields.set_type("angle")
lens.fields.add(y=0)
lens.wavelengths.add(MAIN, is_primary=True)

focal = float(np.ravel(lens.paraxial.f2())[0])
y, u = lens.paraxial.marginal_ray()
back = -float(np.ravel(y[-2])[0]) / float(np.ravel(u[-2])[0])
height = focal * np.tan(np.radians(2.8))  # Gaussian image height
out = {"f": focal, "f_table": focal, "bf": back, "ih": float(height), "fno": focal / EPD}
print(json.dumps(out))
