"""US11256062B2/example-2: camera lens, 14 elements, 97.62 mm, f/2.92. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 12
EPD = 97.62 / 2.92
HALF_FIELD = 12.5

ROWS = [  # radius, thickness, (index, Abbe number)
    (33.942, 6.92, (1.497, 81.5)),  # 1
    (436.947, 0.12, None),
    (65.294, 1.6, (1.89286, 20.4)),
    (37.377, 0.14, None),
    (35.679, 5.7, (1.58313, 59.4)),  # 5
    (-220.264, 1.69, None),
    (73.559, 1.1, (1.59349, 67)),
    (26.95, 4.2, None),
    (-86.908, 1.1, (1.804, 46.5)),
    (33.422, 2.57, (1.95906, 17.5)),  # 10
    (70.271, 18.27, None),
    (INF, 1.03, None),  # 12: stop
    (60.792, 6.67, (1.497, 81.5)),
    (-27.31, 0.99, (1.673, 38.3)),
    (-65.219, 2.14, None),  # 15
    (-88.779, 2.15, (1.881, 40.1)),
    (-52.824, 19.86, None),
    (46.556, 1.0, (1.95375, 32.3)),
    (22.998, 5.8, (1.755, 52.3)),
    (-336.342, 1.0, None),  # 20
    (1033.026, 1.0, (1.48749, 70.2)),
    (33.675, 12.14, None),
    (-30.124, 1.45, (1.497, 81.5)),
    (53.591, 0.14, None),
    (39.693, 5.57, (1.51742, 52.4)),  # 25
    (-952.39, 18.86, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -2.49717e-06, -3.58259e-09, 9.47256e-13, -3.03188e-15),
    6: (0.0, 3.03399e-06, -4.06178e-09, 9.02518e-12, -9.90183e-15),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11256062B2/example-2")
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
lens.fields.add(y=HALF_FIELD)
lens.wavelengths.add(WAVELENGTH, is_primary=True)
lens.ray_tracer.set_aiming("robust")


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


def chief_ray_height(lens):
    try:
        return abs(value(lens.trace_generic(0, 1, 0, 0, WAVELENGTH).y))
    except ValueError:  # no chief ray found
        return np.nan


out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
