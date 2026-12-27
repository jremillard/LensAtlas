"""US12429670B2/embodiment-6: wide-angle lens, 5 elements, 0.95 mm, f/1.37. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 0.95 / 1.37

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.3245, 0.35, (1.536, 56.1)),  # 1
    (-9.99, 0.871, None),
    (INF, 0.066, None),  # 3: stop
    (-4.5807, 0.65, (1.616, 23.5)),
    (-6.8251, 0.05, None),  # 5
    (INF, 0.05, None),
    (1.5396, 0.501, (1.616, 23.5)),
    (-2.0899, 0.182, None),
    (-0.6682, 0.76, (1.535, 56)),
    (-1.0114, 0.05, None),  # 10
    (1.6158, 0.973, (1.634, 20.4)),
    (12.1206, 0.482, None),
    (INF, 0.21, (1.508, 64.2)),
    (INF, 0.309, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A24
    1: (-16.776, 3.1073261e-01, -3.4772009e-01, 3.0870254e-01, -2.0118081e-01, 9.1952392e-02, -2.8295207e-02, 5.5478048e-03, -6.2325648e-04, 3.036644e-05, 0.0, 0.0),
    2: (-90.0, 1.0573376e+00, -2.3092635e+00, 5.2768882e+00, -9.5670755e+00, 1.2450919e+01, -1.1089191e+01, 6.4407681e+00, -2.2089499e+00, 3.3773746e-01, 0.0, 0.0),
    4: (-2.27419, -2.2042096e-01, 1.7208578e+00, -4.289579e+01, 5.3456115e+02, -3.7788991e+03, 1.5341892e+04, -3.3421715e+04, 3.0310835e+04, 0.0, 0.0, 0.0),
    5: (10.4519, -8.4699825e-01, 1.6327696e+00, -6.9742544e+00, 3.1091552e+01, -8.1893865e+01, 1.2439748e+02, -1.0252047e+02, 3.5563585e+01, 0.0, 0.0, 0.0),
    7: (0.0304405, -6.2161491e-01, 1.3662133e+00, -7.4226069e+00, 2.1812317e+01, -3.4855421e+01, 3.3058273e+01, -1.8752745e+01, 5.8991075e+00, -7.9329025e-01, 0.0, 0.0),
    8: (-72.9869, -2.4784333e-01, 4.5014403e+00, -1.8313185e+01, 4.218304e+01, -6.4986551e+01, 6.8825678e+01, -4.9348622e+01, 2.2900865e+01, -6.2107671e+00, 7.4670069e-01, 0.0),
    9: (-0.986723, 1.3877835e+00, -1.2764365e+00, 3.7552723e+00, -1.3527703e+01, 2.6660501e+01, -3.1361715e+01, 2.3114528e+01, -1.0515441e+01, 2.7074352e+00, -3.0261116e-01, 0.0),
    10: (-0.932519, 5.2642066e-01, -1.5000423e+00, 3.9149283e+00, -7.6169547e+00, 1.035725e+01, -9.385729e+00, 5.4892283e+00, -1.9835283e+00, 4.0285286e-01, -3.5253915e-02, 0.0),
    11: (-0.188509, 1.9746938e-01, -1.2439116e+00, 3.4421224e+00, -6.224657e+00, 7.6068181e+00, -6.3662948e+00, 3.6349808e+00, -1.3864988e+00, 3.3619989e-01, -4.6479694e-02, 2.7496044e-03),
    12: (25.9315, -1.1682513e-01, 4.1683277e-01, -7.9982897e-01, 1.2029285e+00, -1.3679212e+00, 1.1036427e+00, -6.1906428e-01, 2.3577382e-01, -5.7869753e-02, 8.2072776e-03, -5.0840105e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12429670B2/embodiment-6")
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
    lens.wavelengths.add(WAVELENGTH, is_primary=True)
    return lens


lens = build(ROWS, EPD)
out = {"f": value(lens.paraxial.f2())}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = value(build(pair, 0.1, first=front, stop=1).paraxial.f2())
print(json.dumps(out))
