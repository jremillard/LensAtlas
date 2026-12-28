"""US8587880B2/example-5: camera lens, 8 elements, 23.45 mm, f/2.05. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 4
EPD = 23.45 / 2.05
HALF_FIELD = 31.3

ROWS = [  # radius, thickness, (index, Abbe number)
    (11.42, 0.91, (1.84666, 23.8)),  # 1
    (7.329, 2.76, (1.883, 40.8)),
    (13.04, 1.3, None),
    (INF, 1.25, None),  # 4: stop
    (15.81, 1.7, (1.83481, 42.7)),  # 5
    (23.25, 1.32, None),
    (-16.9, 0.91, (1.5927, 35.3)),
    (11.56, 4.96, (1.883, 40.8)),
    (-18.04, 0.5, None),
    (888.56, 2.5, (1.6935, 53.2)),  # 10
    (24.99, 3.72, None),
    (-12.5, 1.1, (1.92286, 18.9)),
    (-20.56, 0.2, None),
    (42.06, 3.17, (1.883, 40.8)),
    (615.4, 2.8, None),  # 15
    (INF, 2.33, (1.5168, 64.2)),
    (INF, 0.715617, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, -3.3901719e-04, -2.742077e-04, -1.2706151e-04, 2.8192771e-05, -2.574088e-06, -1.0321955e-07, 7.4809013e-09, 1.8672494e-09, 2.0288672e-10, 9.3873155e-12, -1.281268e-12, -3.6673512e-13, -5.2833973e-14, -4.6366043e-15, -9.4532187e-17, 8.8707068e-17, 2.3868544e-17, -9.7150531e-19),
    11: (-1.0, -1.083455e-03, 1.388129e-03, -1.4949587e-03, 6.8663603e-04, -1.7544353e-04, 2.2965022e-05, -1.2476081e-06, 1.7590763e-07, -6.3143435e-08, 5.2070299e-09, 6.6798868e-10, -9.4591369e-11, -3.2258211e-12, 5.9831308e-13, 2.3277621e-14, -1.1840302e-15, -3.5026e-16, 1.8860737e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US8587880B2/example-5")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
