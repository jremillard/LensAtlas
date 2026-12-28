"""US9389397B2/embodiment-5: wide-angle lens, 6 elements, 3.855 mm, f/2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import IdealMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.555  # um
STOP = 1
EPD = 3.855 / 2
HALF_FIELD = 45.0

ROWS = [  # radius, thickness, index at the wavelength
    (INF, -0.21243, None),  # 1: stop
    (2.35405, 0.358984, 1.565),
    (9.38053, 0.347616, None),
    (-3.01987, 0.275724, 1.514),
    (-3.30736, 0.076238, None),  # 5
    (4.29953, 0.287822, 1.65),
    (3.55801, 0.51693, None),
    (127.0298, 0.583653, 1.514),
    (3.65301, 0.152718, None),
    (3.48632, 1.230082, 1.565),  # 10
    (-1.4478, 0.576011, None),
    (-2.79063, 0.402746, 1.553),
    (2.42439, 0.4, None),
    (INF, 0.2, 1.517),
    (INF, 0.367653, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-14.243409, 1.3668e-01, -1.06189e-01, 7.39397e-02, -2.40283e-02, 0.0, 0.0),
    3: (-50.0, 1.18967e-02, -7.32733e-03, 1.90788e-03, -9.2551e-04, 0.0, 0.0),
    4: (3.409103, 7.5031e-02, -3.70211e-02, -1.39683e-02, 1.27219e-02, 0.0, 0.0),
    5: (5.221734, 9.46718e-03, -3.9247e-03, -3.55149e-02, 1.75827e-02, 0.0, 0.0),
    6: (-47.982482, -7.34242e-02, -3.0447e-02, -1.68824e-02, 6.38014e-03, 0.0, 0.0),
    7: (-14.192989, -3.57153e-02, -1.33749e-02, 4.35743e-03, 5.00149e-04, 0.0, 0.0),
    8: (50.0, -2.34028e-02, 6.50638e-03, 9.23617e-04, -6.36186e-04, 0.0, 0.0),
    9: (-50.0, -3.92451e-02, -4.21034e-04, 2.23932e-03, -1.23239e-03, 0.0, 0.0),
    10: (-41.048747, -3.34677e-02, -7.52133e-04, -6.50117e-05, -4.05581e-07, -1.14897e-05, -4.90373e-05),
    11: (-1.750934, -5.37902e-03, -4.698e-03, 5.35571e-04, 1.32568e-04, 4.29228e-06, -1.46198e-06),
    12: (0.000941, -8.7247e-03, 3.30683e-03, 3.28421e-04, -1.60032e-06, -2.37251e-05, 2.44094e-06),
    13: (-9.034385, -1.3908e-02, 7.04084e-04, 4.0757e-05, -7.95963e-06, 5.42951e-08, 1.85764e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9389397B2/embodiment-5")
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
            material=IdealMaterial(glass) if glass else "air",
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
