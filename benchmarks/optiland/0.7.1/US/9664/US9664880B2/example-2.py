"""US9664880B2/example-2: miniature camera lens, 5 elements, 4.139 mm, f/2.18. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.139 / 2.18

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.52401, 0.729, (1.54488, 54.87)),
    (-11.57505, 0.047, None),
    (-138.71119, 0.274, (1.63351, 23.63)),
    (2.61826, 0.471, None),  # 5
    (-57.57968, 0.276, (1.63351, 23.63)),
    (-271.51584, 0.299, None),
    (-2.35547, 0.684, (1.54488, 54.87)),
    (-1.01168, 0.29, None),
    (3.28275, 0.304, (1.54488, 54.87)),  # 10
    (0.97425, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.613, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.04307281, 1.6348903e-01, -3.4678272e+00, 3.498889e+01, -2.24077e+02, 9.8656539e+02, -3.0960435e+03, 7.0765117e+03, -1.1895631e+04, 1.4624047e+04, -1.2810297e+04, 7.561616e+03, -2.6869927e+03, 4.3258592e+02),
    3: (5.6542987, -1.3679343e-01, 7.5202576e-01, -3.4765499e+00, 9.2773815e+00, -9.5296305e+00, -4.3251292e+00, 1.2913746e+01, -3.2409863e+00, 1.4156147e+01, -5.4297023e+01, 6.1981002e+01, -2.8155076e+01, 4.0367055e+00),
    4: (-348648.51, -2.2815602e-01, 1.9918646e-01, 9.7477404e+00, -9.0054249e+01, 4.4140898e+02, -1.4139516e+03, 3.2059061e+03, -5.3234557e+03, 6.4837268e+03, -5.6368855e+03, 3.2959974e+03, -1.15429e+03, 1.8191954e+02),
    5: (2.2612672, -1.3619068e-01, 6.3636562e-01, -1.6239245e+00, 6.0728193e-01, 7.6905262e+00, -1.5547762e+01, 7.3122848e+00, 8.0506654e-01, 1.1688719e+01, -1.5188077e+01, -3.0517087e+00, 9.6988434e+00, -2.75649e+00),
    6: (-73713.646, -1.260401e-01, -1.7936376e+00, 6.349688e+00, -6.537633e+00, -9.0683285e+00, 2.3128188e+01, -7.2272425e+00, -9.3489638e+00, -1.2176223e+01, 3.3605054e+01, -2.0739231e+01, 3.6357498e+00, 3.9194873e-02),
    7: (54012.271, -5.5727277e-01, 3.8564283e+00, -2.5871574e+01, 1.1917078e+02, -3.9340289e+02, 9.4991078e+02, -1.6905133e+03, 2.2102182e+03, -2.0923027e+03, 1.392248e+03, -6.1627168e+02, 1.6281934e+02, -1.9479787e+01),
    8: (-10.5099829, -2.5235548e-01, 1.2373107e+00, -7.6004956e+00, 3.1971422e+01, -9.3141707e+01, 1.9618604e+02, -3.0446229e+02, 3.4847287e+02, -2.9104607e+02, 1.7326568e+02, -7.0009068e+01, 1.7264197e+01, -1.9631923e+00),
    9: (-3.0389666, -1.6164896e-01, -3.2497259e-01, 4.3722788e+00, -1.8530587e+01, 4.8222786e+01, -8.7567101e+01, 1.1651562e+02, -1.1462264e+02, 8.2166153e+01, -4.1540002e+01, 1.397051e+01, -2.7892767e+00, 2.4808804e-01),
    10: (-166.72002, -1.9063779e-02, -9.7324757e-01, 3.4379313e+00, -7.9817056e+00, 1.4356914e+01, -1.9322405e+01, 1.8943052e+01, -1.3378672e+01, 6.7106462e+00, -2.3250452e+00, 5.2826702e-01, -7.0917292e-02, 4.2839898e-03),
    11: (-4.0923806, -7.5704447e-01, 1.533e+00, -2.1644119e+00, 3.2747069e+00, -4.9851703e+00, 6.0673709e+00, -5.3967187e+00, 3.4438445e+00, -1.562236e+00, 4.9290136e-01, -1.0300533e-01, 1.2828614e-02, -7.2044766e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9664880B2/example-2")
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
