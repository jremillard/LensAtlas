"""US7227706B2/example-1: zoom lens, 12 elements, 6.45 mm, f/3.67. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 6.45 / 3.67

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12
    2: (0.0, -8.351e-05, -5.402e-06, -1.945e-08, 3.76e-09, -1.105e-10),
    17: (0.0, 0.0004554, 4.665e-06, 1.268e-06, -7.947e-08, 2.47e-09),
    18: (0.0, 0.001371, -1.26e-05, 6.382e-06, -9.102e-07, 3.224e-08),
    19: (0.0, 0.00111, -1.78e-05, 5.077e-06, -6.347e-07, 1.957e-08),
    20: (0.0, -5.904e-05, 5.662e-06, -4.165e-07, 1.03e-08, -1.672e-10),
}

ROWS = [  # radius, thickness, (index, Abbe number)
    (36.022, 0.8, (1.66548, 55.14)),  # 1
    (7.2, 2.366, None),
    (INF, 8.0, (2.0033, 28.27)),
    (INF, 1.06, None),
    (-204.085, 0.85, (1.48749, 70.44)),  # 5
    (10.878, 0.01, (1.514, 42.83)),
    (10.878, 1.321, (1.84863, 31.32)),
    (33.417, 14.48, None),
    (INF, 0.8, None),  # 9: stop
    (10.5, 1.591, (1.73739, 52.16)),  # 10
    (-21.318, 1.021, None),
    (-9.125, 1.134, (1.62689, 32.84)),
    (12.736, 0.01, (1.514, 42.83)),
    (12.736, 2.861, (1.49865, 68.85)),
    (-8.246, 0.1, None),  # 15
    (20.141, 0.8, (1.53048, 55.72)),
    (11.199, 1.796, None),
    (-7.396, 1.0, (1.53048, 55.72)),
    (-11.214, 2.058, None),
    (21.188, 1.848, (1.53048, 55.72)),  # 20
    (-15.855, 0.808, None),
    (-13.082, 0.8, (1.8156, 24.2)),
    (-14.804, 7.188, None),
    (INF, 0.5, (1.54426, 69.6)),
    (INF, 0.5, None),  # 25
    (INF, 0.5, (1.5168, 64.2)),
    (INF, 0.8, None),
]


def value(x):
    return float(np.ravel(x)[0])


def build():
    lens = Optic("US7227706B2/example-1")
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
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build()
out = {"f": value(lens.paraxial.f2())}
out["bf"] = paraxial_focus(lens)
print(json.dumps(out))
