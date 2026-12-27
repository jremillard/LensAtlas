"""US11262563B2/example-3: camera lens, 8 elements, 23.67 mm, f/2.06. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.67 / 2.06
HALF_FIELD = 30.6

ROWS = [  # radius, thickness, (index, Abbe number)
    (26.74042, 0.53, (1.74077, 27.79)),  # 1
    (13.06075, 2.4, (1.883, 39.22)),
    (58.74897, 1.8, None),
    (INF, 6.886, None),  # 4: stop
    (-11.08523, 0.52, (1.76182, 26.52)),  # 5
    (27.36529, 3.8, (1.883, 39.22)),
    (-18.25742, 0.2, None),
    (39.9809, 5.0, (1.8061, 40.73)),
    (-24.10765, 1.252, None),
    (-107.61836, 2.57, (1.5176, 63.5)),  # 10
    (-360.42011, 5.438, None),
    (-11.83321, 0.61, (1.62588, 35.7)),
    (-104.66423, 0.15, None),
    (77.02833, 1.85, (1.762, 40.1)),
    (INF, 3.203, None),  # 15
    (INF, 1.3, (1.5168, 64.2)),
    (INF, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    8: (0.0, -6.1075244e-06, -2.3956172e-09, -9.6168237e-10, -5.6017673e-12, -4.9653673e-14, -6.5135868e-16, 5.3856444e-18, -1.6111486e-19, -2.8157439e-21),
    9: (0.0, 4.3548047e-05, -8.6764879e-08, -1.957976e-11, -8.2242257e-12, -5.1101334e-14, -1.2916471e-16, 4.1126898e-18, -3.1680231e-19, 3.8546092e-22),
    10: (0.0, 8.1886493e-05, 2.4228543e-07, 1.1286575e-09, 7.5974704e-12, 4.4542992e-14, 1.8573354e-16, -5.6130094e-19, -1.4764204e-21, -4.8611564e-22),
    11: (0.0, 4.4600956e-05, 8.6113251e-08, 1.8201452e-09, 5.6895575e-12, 2.7631387e-14, 4.7971052e-16, 6.3299884e-18, 4.264506e-20, -1.5732072e-22),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11262563B2/example-3")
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
# From surface 14, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[13:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
