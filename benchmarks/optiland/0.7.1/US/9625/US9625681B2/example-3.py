"""US9625681B2/example-3: miniature camera lens, 5 elements, 4.198 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.198 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.329, None),  # 1: stop
    (1.32502, 0.498, (1.544, 55.9)),
    (-6.39502, 0.055, None),
    (-13.43033, 0.2, (1.634, 23.8)),
    (2.02977, 0.407, None),  # 5
    (-20.07914, 0.224, (1.634, 23.8)),
    (-7.41746, 0.876, None),
    (-17.49205, 0.391, (1.544, 55.9)),
    (-0.8778, 0.143, None),
    (-1.15602, 0.205, (1.544, 55.9)),  # 10
    (2.18741, 1.1, None),
    (INF, 0.3, (1.517, 64.2)),
    (INF, 0.000411, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-4.4887066, 2.4057431e-01, -8.1154332e-02, -5.5692811e-03, 3.0343883e-02, 1.7357156e-01, -1.4997032e-01),
    3: (-204.72622, 2.4014645e-02, 4.7196342e-02, -2.3507685e-04, 4.5058668e-02, -1.9809017e-01, 8.847246e-02),
    4: (128.38531, 7.7315613e-03, 1.6196312e-01, -7.6843673e-02, -1.0880257e-01, -1.1579168e-01, 1.6672223e-01),
    5: (3.5786401, -1.55923e-01, 3.0962513e-01, -3.2704077e-01, 5.0389271e-02, -3.0777038e-02, 1.5716758e-01),
    6: (532.95407, -2.4368213e-01, 1.3070219e-01, -2.0751928e-01, 1.8803017e-01, 5.307549e-01, -4.5361889e-01),
    7: (57.107139, -1.8343421e-01, 1.0382915e-01, -7.9873656e-02, 6.4440668e-02, 2.2894711e-01, -9.2138306e-02),
    8: (95.262968, -1.824376e-01, 7.7594938e-02, -5.3650777e-02, 7.1871384e-03, -9.5478118e-04, 2.0825439e-03),
    9: (-3.4355781, -4.974051e-02, 4.4986356e-02, -2.5590476e-02, 7.9016391e-03, 2.8862971e-04, -4.6087356e-04),
    10: (-4.7189675, 2.4879091e-02, -7.1722005e-03, 1.883656e-03, -1.137496e-04, -1.1859333e-05, 1.1300339e-06),
    11: (-31.770637, -6.9016962e-02, 1.4153212e-02, -3.4211094e-03, 2.4031438e-04, -4.1393964e-07, 6.683037e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9625681B2/example-3")
lens.surfaces.add(index=0, thickness=INF)
for i, (radius, thickness, glass) in enumerate(ROWS, start=1):
    extra = {}
    if i in ASPHERES:
        conic, *terms = ASPHERES[i]
        extra = {
            "surface_type": "even_asphere",
            "conic": conic,
            "coefficients": [0.0, *terms],  # starts with r^2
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
