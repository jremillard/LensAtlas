"""US9488801B1/embodiment-4: miniature camera lens, 4 elements, 3.507 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 3.507 / 2.23
HALF_FIELD = 39.4017

ROWS = [  # radius, thickness, (index, Abbe number)
    (1.563847, 0.766, (1.515, 56.55)),  # 1: stop
    (-90.0, 0.044, None),
    (12.459639, 0.29, (1.642, 22.46)),
    (3.673547, 0.489, None),
    (-3.190597, 0.997, (1.544, 56.09)),  # 5
    (-0.784372, 0.03, None),
    (90.0, 0.508, (1.515, 56.55)),
    (0.785546, 0.286, None),
    (INF, 0.21, (1.517, 64.13)),
    (INF, 0.82, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.1856652, -1.016637e-02, -8.714509e-02, 2.635062e-01, -6.736484e-01, 8.317448e-01, -5.558668e-01, 1.073077e-01, 0.0, 0.0),
    2: (-1063.089, -2.210979e-01, 1.047406e-01, -2.491387e-01, 3.830277e-01, -1.203248e-01, -2.062173e-01, 8.919934e-02, 0.0, 0.0),
    3: (-881.7809, -1.159616e-01, 1.32954e-01, -1.161372e+00, 4.83271e+00, -1.084333e+01, 1.5157e+01, -1.284873e+01, 5.909368e+00, -1.119378e+00),
    4: (6.226942, 3.164265e-02, -2.254061e-02, 6.987919e-02, -2.924418e-02, 3.157249e-02, 1.126484e-02, -6.62892e-03, 0.0, 0.0),
    5: (8.29987, 1.764761e-02, 9.37259e-02, -1.025491e+00, 3.457054e+00, -6.799722e+00, 8.510945e+00, -6.472109e+00, 2.681047e+00, -4.619522e-01),
    6: (-6.012735, -5.054495e-01, 1.386596e+00, -3.19657e+00, 5.005168e+00, -5.185228e+00, 3.492638e+00, -1.451828e+00, 3.354745e-01, -3.28494e-02),
    7: (-60.81157, -1.415905e-01, -4.120596e-02, 1.001778e-01, -4.767279e-02, 1.062763e-02, -1.169314e-03, 5.045912e-05, 0.0, 0.0),
    8: (-5.8866, -1.06951e-01, 4.814001e-02, -1.667447e-02, 4.031905e-03, -6.770646e-04, 7.190984e-05, -3.601511e-06, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9488801B1/embodiment-4")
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
