"""US9448388B2/embodiment-3: wide-angle lens, 5 elements, 2.397 mm, f/1.8. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.397 / 1.8
HALF_FIELD = 50.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.06992, None),  # 1: stop
    (2.18692, 0.314904, (1.565, 54.5)),
    (5.98456, 0.303361, None),
    (3.51198, 0.2, (1.65, 21.4)),
    (2.38309, 0.090275, None),  # 5
    (5.58675, 0.577767, (1.565, 58)),
    (189.7979, 0.215695, None),
    (-2.45147, 0.652764, (1.565, 58)),
    (-0.90824, 0.05, None),
    (1.01186, 0.42186, (1.65, 21.4)),  # 10
    (0.60259, 0.7, None),
    (INF, 0.2, (1.517, 64.2)),
    (INF, 0.330499, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-26.350272, 2.67349e-01, -5.53953e-01, 6.98444e-01, -5.43333e-01, -2.63851e-06, -3.44067e-06),
    3: (-17.489157, -4.57997e-02, -2.34781e-01, 5.43736e-01, -1.04531e+00, 5.62774e-01, -2.62499e-07),
    4: (13.01426, -2.56216e-01, -2.48564e-02, -1.97287e-01, -8.38614e-02, -1.37194e-02, 1.17763e-04),
    5: (-19.801732, -3.52362e-02, 2.9215e-03, -1.26932e-01, 1.1715e-01, -2.85024e-02, -6.03729e-03),
    6: (-1.734065, -1.37493e-01, 1.89278e-01, -1.31261e-01, 4.75596e-02, -4.31527e-03, -1.65061e-03),
    7: (-50.0, -4.38314e-02, -2.41933e-02, 2.63258e-02, -4.45962e-03, -2.92652e-02, 1.17027e-02),
    8: (-28.152217, -1.97259e-02, -3.56832e-02, 2.80783e-02, 7.6519e-03, -2.61612e-02, 5.96716e-03),
    9: (-2.25509, -5.95402e-02, -1.89971e-03, -1.21582e-02, -6.63077e-04, 9.30398e-03, -1.90606e-03),
    10: (-4.731395, -6.84783e-02, -1.11597e-02, 1.53746e-03, -4.76961e-03, 3.96073e-03, -8.40673e-04),
    11: (-3.136571, -6.5736e-02, 8.0456e-03, -5.32614e-04, 2.86538e-05, 3.05329e-06, -3.06993e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9448388B2/embodiment-3")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
            is_stop=i == stop,
            **extra,
        )
    lens.surfaces.add(index=len(table) + 1)
    lens.set_aperture("EPD", epd)
    lens.fields.set_type("angle")
    lens.fields.add(y=0)
    lens.fields.add(y=angle)
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def chief_ray_height(lens):
    lens.ray_tracer.set_aiming("robust")
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": value(lens.paraxial.f2())}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
