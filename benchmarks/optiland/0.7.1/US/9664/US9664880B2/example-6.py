"""US9664880B2/example-6: miniature camera lens, 5 elements, 4.133 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.133 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.5276, 0.729, (1.54488, 54.87)),
    (-9.58927, 0.047, None),
    (-88.08071, 0.274, (1.63351, 23.63)),
    (2.52432, 0.471, None),  # 5
    (56.2963, 0.276, (1.63351, 23.63)),
    (46.25748, 0.299, None),
    (-2.1659, 0.684, (1.54488, 54.87)),
    (-0.88537, 0.29, None),
    (76.0, 0.304, (1.54488, 54.87)),  # 10
    (1.17993, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.609, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.2385247, 1.5815861e-01, -3.5316559e+00, 3.5242533e+01, -2.2461033e+02, 9.8710169e+02, -3.0961456e+03, 7.0763503e+03, -1.189566e+04, 1.4623975e+04, -1.2810015e+04, 7.5617474e+03, -2.6874425e+03, 4.3278129e+02),
    3: (13.625309, -8.3404086e-02, 7.0570237e-01, -3.5651818e+00, 9.3353826e+00, -9.207897e+00, -4.7889629e+00, 1.2944247e+01, -2.8382889e+00, 1.3709217e+01, -5.4062564e+01, 6.1936014e+01, -2.8135722e+01, 4.0176352e+00),
    4: (-342923.85, -2.1487739e-01, 1.8700472e-01, 9.7686939e+00, -9.0177394e+01, 4.4154716e+02, -1.4138205e+03, 3.2057871e+03, -5.3239092e+03, 6.4841632e+03, -5.6366811e+03, 3.2958777e+03, -1.1545702e+03, 1.8208313e+02),
    5: (1.4167534, -1.5811019e-01, 7.8831398e-01, -1.9726569e+00, 7.6387973e-01, 7.8938944e+00, -1.5326458e+01, 6.8502339e+00, 6.9806014e-01, 1.1617276e+01, -1.5030861e+01, -2.7747232e+00, 9.91101e+00, -3.1288719e+00),
    6: (-1061301.4, 2.4704267e-01, -3.155958e+00, 8.2676191e+00, -7.325476e+00, -9.397604e+00, 2.2985195e+01, -7.109106e+00, -8.8676686e+00, -1.2141265e+01, 3.3420933e+01, -2.0888473e+01, 3.5171796e+00, 2.1434763e-01),
    7: (1720.547, -4.7174933e-01, 3.6869978e+00, -2.5752587e+01, 1.1917628e+02, -3.9352648e+02, 9.5012082e+02, -1.6906047e+03, 2.2101726e+03, -2.0923217e+03, 1.3922811e+03, -6.1625857e+02, 1.6282196e+02, -1.949075e+01),
    8: (-12.245456, -2.3265455e-01, 1.1564766e+00, -7.5241389e+00, 3.2013694e+01, -9.3135672e+01, 1.9612931e+02, -3.044706e+02, 3.4847772e+02, -2.9103399e+02, 1.7326663e+02, -7.0010539e+01, 1.7263348e+01, -1.9629635e+00),
    9: (-4.2475852, -3.2038439e-01, -1.9572053e-01, 4.3981824e+00, -1.8558412e+01, 4.8221549e+01, -8.7565394e+01, 1.1651146e+02, -1.1462405e+02, 8.2167549e+01, -4.1539359e+01, 1.3970679e+01, -2.7891714e+00, 2.4789505e-01),
    10: (-1619954.7, 3.2299411e-02, -9.7649258e-01, 3.4095193e+00, -7.978383e+00, 1.4361118e+01, -1.9321765e+01, 1.8942685e+01, -1.3378739e+01, 6.7106476e+00, -2.3250713e+00, 5.2826472e-01, -7.0916089e-02, 4.285581e-03),
    11: (-3.7052502, -7.655732e-01, 1.5328401e+00, -2.1490082e+00, 3.2640963e+00, -4.9841861e+00, 6.067726e+00, -5.3965203e+00, 3.4438006e+00, -1.5622267e+00, 4.9288983e-01, -1.0300628e-01, 1.2829483e-02, -7.2043157e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9664880B2/example-6")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            extra = {
                "surface_type": "odd_asphere",
                "conic": conic,
                "coefficients": [0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


def paraxial_focus(lens):
    """Distance from the last surface of the table, for light parallel to the axis."""
    y, u = lens.paraxial.marginal_ray()
    return -value(y[-2]) / value(u[-2])


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
