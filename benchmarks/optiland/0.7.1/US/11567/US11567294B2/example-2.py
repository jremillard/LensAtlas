"""US11567294B2/example-2: camera lens, 7 elements, 20 mm, f/1.22. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 6
EPD = 20 / 1.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (15.8688, 3.0112, (1.70504, 53.34)),  # 1
    (40.0579, 0.2809, None),
    (11.9187, 3.9303, (1.8583, 40.15)),
    (INF, 0.8094, (1.74591, 25.96)),
    (7.9375, 2.2566, None),  # 5
    (INF, 0.9467, None),  # 6: stop
    (-279.4345, 0.7938, (1.73995, 26.96)),
    (7.8809, 3.933, (1.8234, 42.16)),
    (-70.8083, 0.2943, None),
    (32.1787, 4.1266, (1.89607, 34.68)),  # 10
    (-97.437, 2.3578, None),
    (-16.6814, 0.9437, (1.57718, 58.85)),
    (-437.1354, 0.8236, None),
    (INF, 4.3554, (1.48317, 69.78)),
    (INF, 0.001098, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A19
    1: (0.0, 8.32522780671e-20, 1.97139220549e-04, -8.14830060485e-05, -1.78523301755e-06, 5.00093632932e-06, -2.01006326179e-07, -1.6258606186e-07, 8.0284285907e-09, 3.21435926726e-09, -1.25841502631e-10, -3.95114488881e-11, 8.5626483817e-13, 2.84101492191e-13, -1.79822775488e-15, -9.32964843676e-16, 0.0, 0.0),
    2: (0.0, -5.25446879511e-20, 2.75797057035e-04, -9.2186367416e-05, -1.05939544961e-05, 7.62418351126e-06, 2.37030061595e-07, -3.40354434515e-07, -6.32468114389e-10, 8.78723582983e-09, -7.33040191726e-11, -1.31196702413e-10, 1.26756245226e-12, 1.05273629881e-12, -6.59016147259e-15, -3.51745715125e-15, 0.0, 0.0),
    12: (0.0, -2.6366100183e-19, 7.6906248588e-04, -7.18299861513e-04, -3.08191153641e-04, 1.50573726118e-04, 4.39228040393e-05, -1.57941357509e-05, -4.28451185219e-06, 9.71926363898e-07, 2.71578958427e-07, -3.62108448017e-08, -1.04315161236e-08, 7.94286727242e-10, 2.15017706391e-10, -9.21696448554e-12, -1.79494919263e-12, 4.14669863561e-14),
    13: (0.0, 5.47584763622e-19, 5.58824086012e-04, -5.82014482848e-04, -2.29317418771e-04, 1.13286655116e-04, 2.89734819894e-05, -1.25227096387e-05, -2.07231984985e-06, 7.8428937508e-07, 9.25637246389e-08, -2.93262080469e-08, -2.55738498084e-09, 6.47330644407e-10, 3.94270153628e-11, -7.76955539348e-12, -2.54988418907e-13, 3.9006917488e-14),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US11567294B2/example-2")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
