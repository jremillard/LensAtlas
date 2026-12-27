"""US9678312B2/example-3: wide-angle lens, 7 elements, 2.98 mm, f/1.81. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 7
EPD = 2.98 / 1.81

ROWS = [  # radius, thickness, (index, Abbe number)
    (99.7615, 0.75, (1.7725, 49.6)),  # 1
    (3.8131, 3.3532, None),
    (20.2374, 1.7159, (1.95906, 17.47)),
    (-22.9079, 0.6577, None),
    (214.5376, 2.827, (1.6968, 55.53)),  # 5
    (-7.429, 0.15, None),
    (INF, 0.5, None),  # 7: stop
    (-6.1283, 0.85, (1.95906, 17.47)),
    (26.5296, 0.4002, None),
    (-136.1837, 2.1922, (1.8061, 40.93)),  # 10
    (-5.1997, 0.11, None),
    (6.1283, 3.7129, (1.62299, 58.16)),
    (-7.7491, 1.331, None),
    (-4.8529, 0.7, (1.84666, 23.78)),
    (-22.7951, 1.006, None),  # 15
    (INF, 1.0, (1.5168, 64.2)),
    (INF, 0.3, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    10: (0.0, 2.5903985e-03, -1.0552434e-02, 9.4244248e-03, -6.4904879e-03, 2.0006832e-03, -3.7284039e-04, 2.9666995e-04, -2.1270812e-04, 4.4707931e-05),
    11: (0.0, 1.6673551e-03, -4.6057934e-03, 4.1186081e-03, -2.3488634e-03, 4.1564402e-04, 1.018021e-04, -2.9795017e-05, -1.2731743e-05, 3.4597527e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9678312B2/example-3")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
