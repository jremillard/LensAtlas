"""US10698182B2/example-6: camera lens, 10 elements, 19.701 mm, f/2.41. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 19.701 / 2.41

ROWS = [  # radius, thickness, (index, Abbe number)
    (90.90973, 1.0, (1.52001, 65.53)),  # 1
    (13.06874, 6.18, None),
    (499.81563, 2.7, (1.5168, 64.2)),
    (-696.53325, 3.5, None),
    (-164.13825, 1.51, (1.64769, 33.79)),  # 5
    (15.09837, 4.987, (1.883, 39.22)),
    (-31.67425, 4.764, None),
    (INF, 3.0, None),  # 8: stop
    (-14.09474, 2.085, (1.9027, 31)),
    (-62.13755, 0.146, None),  # 10
    (INF, 3.326, (1.6968, 55.53)),
    (-13.54028, 0.62, (1.58144, 40.75)),
    (55.54296, 4.615, (1.7725, 49.6)),
    (-13.73764, 4.442, None),
    (-71.42398, 0.54, (1.74, 28.3)),  # 15
    (96.74591, 8.97, None),
    (46.52944, 2.4, (1.618, 63.33)),
    (499.93533, 11.149, None),
    (INF, 2.85, (1.5168, 64.2)),
    (INF, 1.003, None),  # 20
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (0.0, 7.2587391e-04, -6.5383815e-04, 3.2210469e-04, -8.4832763e-05, 7.8868936e-06, 1.6521319e-06, -5.4869273e-07, 3.7154653e-08, 7.2811294e-09, -1.4596936e-09, 3.4619902e-11, 1.3531937e-11, -1.2297482e-12, -1.4231022e-14, 6.1448417e-15, -2.192328e-16, 0.0, 0.0),
    4: (0.0, 0.0, -2.1162146e-05, 5.9237633e-05, -2.9523893e-05, 5.4782331e-06, 2.3676731e-07, -2.5820094e-07, 3.0514338e-08, 2.4324978e-09, -8.4715155e-10, 4.1379927e-11, 7.1367844e-12, -9.0017291e-13, 1.566758e-15, 4.5185527e-15, -1.9304191e-16, 0.0, 0.0),
    9: (0.0, 2.5097885e-05, 3.1024871e-04, -9.0497954e-05, 3.4785939e-05, -2.954107e-06, -2.8268852e-06, 6.5043239e-07, 1.0752534e-07, -4.7850328e-08, -7.5047572e-10, 1.9095988e-09, -9.4465978e-11, -4.0324786e-11, 2.369923e-12, 4.7071204e-13, 4.6207513e-14, -1.9641439e-14, 1.1879499e-15),
    10: (0.0, 3.5069803e-04, 9.7318891e-05, 8.3579223e-07, 3.7140023e-05, -1.0284337e-05, -2.5921854e-06, 1.2428621e-06, 5.5700502e-08, -7.6201919e-08, 2.8323988e-09, 2.6397442e-09, -2.0928279e-10, -5.2972223e-11, 5.592687e-12, 5.617978e-13, -6.9039557e-14, -2.5566473e-15, 3.4290344e-16),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10698182B2/example-6")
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
# From surface 18, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[17:-1])
)
print(json.dumps(out))
