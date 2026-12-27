"""US9110231B2/embodiment-9: camera lens, 9 elements, 1 mm, f/2.08. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 9
EPD = 1 / 2.08
HALF_FIELD = 42.8528

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.7491, 0.0601, (1.80139, 45.4)),  # 1
    (0.6546, 0.3623, None),
    (-36.8291, 0.0515, (1.58913, 61.3)),
    (1.0142, 0.0043, None),
    (0.9005, 0.307, (1.99537, 28.5)),  # 5
    (-1.3963, 0.0515, (1.97805, 20.8)),
    (4.2045, 0.0586, (1.99537, 29.1)),
    (-29.5201, 0.3146, None),
    (INF, 0.2665, None),  # 9: stop
    (-1.4339, 0.0473, (1.98775, 20.7)),  # 10
    (13.0135, 0.0088, None),
    (-18.8711, 0.3746, (1.76004, 48.6)),
    (-0.8531, 0.0043, None),
    (-5.9366, 0.3026, (1.78967, 47.1)),
    (-0.8692, 0.0666, None),  # 15
    (3.7765, 0.0515, (1.76108, 26)),
    (1.3006, 1.405121, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -9.55427e-02, 3.43777e-01, -4.4557e+00, 1.55699e+01, -2.65335e+01),
    10: (0.0, -1.32383e+00, 1.84372e+00, -6.54946e+01, 4.24955e+02, -1.62907e+03),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9110231B2/embodiment-9")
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
