"""US9664880B2/example-8: miniature camera lens, 5 elements, 4.126 mm, f/2.17. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.126 / 2.17

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.54063, 0.729, (1.54488, 54.87)),
    (-10.36558, 0.047, None),
    (-81.40133, 0.274, (1.63351, 23.63)),
    (2.57836, 0.471, None),  # 5
    (56.2963, 0.276, (1.63351, 23.63)),
    (38.26612, 0.299, None),
    (-2.37851, 0.684, (1.54488, 54.87)),
    (-0.9882, 0.29, None),
    (3.88891, 0.304, (1.54488, 54.87)),  # 10
    (1.00445, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.626, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (-0.0964217, 1.8111977e-01, -3.598044e+00, 3.5426681e+01, -2.2482978e+02, 9.8716194e+02, -3.0959987e+03, 7.0762414e+03, -1.1895744e+04, 1.4624068e+04, -1.2809922e+04, 7.5615929e+03, -2.6873799e+03, 4.3277675e+02),
    3: (19.73237, -8.8269323e-02, 6.4498212e-01, -3.4434705e+00, 9.4468743e+00, -9.5797819e+00, -4.6500667e+00, 1.3085822e+01, -2.9626469e+00, 1.3912222e+01, -5.4219208e+01, 6.189866e+01, -2.8153015e+01, 4.073571e+00),
    4: (-342923.85, -2.3099988e-01, 1.3981511e-01, 9.9556901e+00, -9.0271704e+01, 4.4138557e+02, -1.4138295e+03, 3.2059466e+03, -5.3236328e+03, 6.4838074e+03, -5.6366875e+03, 3.2958717e+03, -1.1545154e+03, 1.8209437e+02),
    5: (1.4557393, -1.6400227e-01, 7.9112303e-01, -1.9971401e+00, 8.5596328e-01, 7.9093611e+00, -1.5602071e+01, 6.9667558e+00, 7.8819373e-01, 1.1732135e+01, -1.5114647e+01, -2.7736605e+00, 9.7506522e+00, -3.0336118e+00),
    6: (-1061301.4, 1.6580867e-01, -2.9797931e+00, 8.2803906e+00, -7.6430247e+00, -9.1900063e+00, 2.3019753e+01, -6.9972727e+00, -9.0310657e+00, -1.2214095e+01, 3.3467965e+01, -2.0875165e+01, 3.6134084e+00, 1.4553181e-01),
    7: (1176.7077, -5.7266526e-01, 3.8983328e+00, -2.5946356e+01, 1.1923649e+02, -3.9341493e+02, 9.4995773e+02, -1.6905713e+03, 2.2102047e+03, -2.0923102e+03, 1.3922676e+03, -6.1625434e+02, 1.6281322e+02, -1.9486857e+01),
    8: (-8.3590236, -2.0569254e-01, 1.1330223e+00, -7.5011781e+00, 3.1979287e+01, -9.3158547e+01, 1.9616651e+02, -3.0446593e+02, 3.4848464e+02, -2.9104686e+02, 1.7326385e+02, -7.0008483e+01, 1.7263596e+01, -1.9626633e+00),
    9: (-3.776992, -2.6468158e-01, -2.1304226e-01, 4.3367228e+00, -1.8531752e+01, 4.8229163e+01, -8.7566336e+01, 1.1651186e+02, -1.1462425e+02, 8.2167087e+01, -4.1539228e+01, 1.3970622e+01, -2.7893297e+00, 2.4798436e-01),
    10: (-196.43736, -2.772211e-03, -9.7319844e-01, 3.4258916e+00, -7.9807177e+00, 1.4358314e+01, -1.9321825e+01, 1.8942948e+01, -1.3378684e+01, 6.7106704e+00, -2.3250736e+00, 5.2825855e-01, -7.0917072e-02, 4.2860896e-03),
    11: (-3.8519647, -7.6540088e-01, 1.546662e+00, -2.1708106e+00, 3.2742218e+00, -4.9845669e+00, 6.067474e+00, -5.3967696e+00, 3.4438499e+00, -1.5622278e+00, 4.928973e-01, -1.0300581e-01, 1.2828732e-02, -7.2040854e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9664880B2/example-8")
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
