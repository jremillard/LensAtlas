"""US12099168B2/embodiment-5: telephoto lens, 7 elements, 35.719 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 35.719 / 2.4
HALF_FIELD = 6.22

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.00400149, 8.0, (1.544, 55.96)),  # 1
    (-79.13139679, 0.371, None),
    (-256.1496951, 1.983, (1.635, 23.96)),
    (20.7275614, 1.732, None),
    (INF, -0.849, None),  # 5: stop
    (12.78726634, 2.767, (1.544, 55.96)),
    (16.37813476, 5.294, None),
    (64.83551032, 1.37, (1.544, 55.96)),
    (29.30546727, 4.347, None),
    (-135.2776651, 2.62, (1.635, 23.96)),  # 10
    (-59.82903995, 5.303, None),
    (40.62288963, 3.276, (1.635, 23.96)),
    (31.68238653, 1.125, None),
    (89.25062439, 1.017, (1.661, 20.36)),
    (-466.5593131, 0.125, None),  # 15
    (INF, 0.3, (1.517, 64.17)),
    (INF, 1.001, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (0.0000000000000000006495441, -1.453586e-05, 1.576923e-07, -1.472733e-08, 6.156107e-10, -1.716277e-11, 2.228603e-13, -1.007034e-15, 0.0),
    2: (0.00000000000000000000000000044859, -1.432057e-04, -3.102899e-05, 3.833557e-06, -1.877603e-07, 4.635536e-09, -5.771966e-11, 2.929955e-13, 0.0),
    3: (-0.0000000000007094343, -7.770166e-05, -4.791787e-05, 5.318755e-06, -2.44786e-07, 5.726525e-09, -6.848178e-11, 3.430828e-13, 0.0),
    4: (-2.341687, -3.130151e-04, 7.924908e-06, -1.062887e-06, 1.302306e-07, -5.979255e-09, 1.116321e-10, -6.948886e-13, 0.0),
    6: (-7.499086, -3.072845e-04, 5.715827e-05, -5.352456e-06, 2.630187e-07, -6.655143e-09, 6.864396e-11, 0.0, 0.0),
    7: (-0.4885681, -3.317329e-04, 6.869176e-05, -5.228396e-06, 9.47489e-08, 5.447162e-09, -2.651393e-10, 3.433839e-12, 0.0),
    8: (-0.0000001973795, -4.194953e-04, 2.273061e-04, -2.498213e-05, 9.370863e-07, 2.151038e-09, -9.114866e-10, 1.359254e-11, 0.0),
    9: (0.0000000000000002149367, -6.726406e-04, 2.555062e-04, -2.627674e-05, 3.707401e-07, 7.957654e-08, -4.71993e-09, 8.035198e-11, 0.0),
    10: (-0.0000000000002352974, -7.344151e-04, 1.416869e-04, -2.121117e-05, 1.571272e-06, -1.084296e-07, 8.367862e-09, -4.122174e-10, 8.390643e-12),
    11: (0.00000000000000000000000000019633, -1.742441e-04, 1.235689e-04, -2.177395e-05, 2.110237e-06, -1.774295e-07, 1.278818e-08, -5.603857e-10, 1.047003e-11),
    12: (-0.00000000008752247, 8.662455e-04, 1.219232e-04, -2.356675e-05, 1.99862e-06, -1.056345e-07, 3.587298e-09, -5.4746e-11, 0.0),
    13: (-58.14253, 8.191814e-04, 1.299959e-04, -2.623712e-05, 3.949334e-07, 1.041019e-07, -5.89142e-09, 9.891621e-11, 0.0),
    14: (-0.00000000246619, 5.449336e-03, -1.647891e-03, 1.978671e-04, -2.052819e-05, 1.528948e-06, -5.863833e-08, 7.827346e-10, 0.0),
    15: (-90.0, 1.255921e-02, -2.914498e-03, 3.17679e-04, -2.45624e-05, 1.435994e-06, -5.025789e-08, 6.996508e-10, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12099168B2/embodiment-5")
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
