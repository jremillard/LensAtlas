"""US9207436B2/example-1: miniature camera lens, 5 elements, 4.05 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.05 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.204, None),  # 1: stop
    (1.49799, 0.663, (1.54488, 54.87)),
    (63.53558, 0.047, None),
    (39.00176, 0.281, (1.63351, 23.63)),
    (3.24397, 0.468, None),  # 5
    (-31.71842, 0.281, (1.61399, 25.48)),
    (16.94688, 0.308, None),
    (-2.99111, 0.709, (1.54488, 54.87)),
    (-0.86229, 0.273, None),
    (-6.14778, 0.338, (1.54488, 54.87)),  # 10
    (1.36372, 0.557, None),
    (INF, 0.308, (1.567, 37.8)),
    (INF, 0.586, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.17136755, -6.7581677e-02, 6.9832513e-01, -4.9058974e+00, 3.3754755e+01, -1.9351551e+02, 8.2142811e+02, -2.5139143e+03, 5.6019836e+03, -9.1746715e+03, 1.0988746e+04, -9.3795043e+03, 5.3948376e+03, -1.8678202e+03, 2.9296228e+02),
    3: (-2012.6479, -1.3596379e-01, 6.3159193e-01, -1.13041e+00, -1.1794215e+00, 7.9236802e+00, -9.073795e+00, -4.141707e+00, 1.1135568e+01, -1.6081787e+00, 1.0424162e+01, -4.0365013e+01, 4.3992134e+01, -1.928933e+01, 2.7360196e+00),
    4: (-34.82566, -4.9588064e-02, 8.0195692e-02, -2.2044635e-01, 8.6573499e+00, -7.7269417e+01, 3.6874555e+02, -1.1488123e+03, 2.5367418e+03, -4.1061202e+03, 4.8733697e+03, -4.1258346e+03, 2.3500231e+03, -8.0310403e+02, 1.2379954e+02),
    5: (-0.85749983, 4.5587219e-02, -4.4856831e-01, 2.0451999e+00, -4.1737346e+00, 1.7820187e+00, 8.2849359e+00, -1.3693672e+01, 4.4138082e+00, 1.7603356e-02, 1.1388246e+01, -1.2277834e+01, -3.7072287e+00, 1.0247387e+01, -3.8648786e+00),
    6: (-8544063.9, -9.798841e-02, 6.0993707e-01, -3.5492764e+00, 6.6643543e+00, -2.694857e+00, -1.1826905e+01, 1.9246918e+01, -4.6215513e+00, -7.5445912e+00, -6.9891228e+00, 2.2453523e+01, -1.5606266e+01, 3.5770822e+00, 4.5460492e-02),
    7: (17.384281, 1.2797804e-02, -5.2730745e-01, 3.5561448e+00, -2.3089785e+01, 1.0249622e+02, -3.2829445e+02, 7.7189714e+02, -1.3383419e+03, 1.704628e+03, -1.5721431e+03, 1.0193764e+03, -4.3976632e+02, 1.1314568e+02, -1.311878e+01),
    8: (-0.47290267, -6.4274719e-02, 1.3337898e-01, 5.5843763e-01, -6.2415051e+00, 2.7327163e+01, -7.7706869e+01, 1.5926002e+02, -2.4088766e+02, 2.6873205e+02, -2.186672e+02, 1.2681453e+02, -4.996113e+01, 1.2028805e+01, -1.3351244e+00),
    9: (-1.22232234, 6.0913229e-03, 2.8679653e-01, -7.1300486e-01, 3.9356918e+00, -1.5808e+01, 4.0201415e+01, -7.1161291e+01, 9.2219109e+01, -8.8379855e+01, 6.1746727e+01, -3.0420613e+01, 9.9672623e+00, -1.9426319e+00, 1.7001489e-01),
    10: (-2.9016179, -1.0297422e-01, 4.028633e-01, -1.1402281e+00, 2.981489e+00, -6.7856001e+00, 1.197756e+01, -1.5694404e+01, 1.4992104e+01, -1.0320218e+01, 5.0434954e+00, -1.7026101e+00, 3.7684312e-01, -4.9146486e-02, 2.8609767e-03),
    11: (-1.0060884334, 1.0962631e-02, -8.642308e-01, 1.5063886e+00, -1.9509549e+00, 2.8088238e+00, -4.1550984e+00, 4.9292965e+00, -4.2717179e+00, 2.6559612e+00, -1.173989e+00, 3.6091112e-01, -7.349052e-02, 8.9171564e-03, -4.8732945e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207436B2/example-1")
    lens.surfaces.add(index=0, thickness=INF)
    for i, (radius, thickness, glass) in enumerate(table, start=1):
        extra = {}
        number = first + i - 1  # in the lens
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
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
