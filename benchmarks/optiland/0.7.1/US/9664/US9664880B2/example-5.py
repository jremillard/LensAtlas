"""US9664880B2/example-5: miniature camera lens, 5 elements, 4.142 mm, f/2.2. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.142 / 2.2

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.209, None),  # 1: stop
    (1.51076, 0.729, (1.54488, 54.87)),
    (-8.72375, 0.047, None),
    (-90.15044, 0.274, (1.63351, 23.63)),
    (2.44168, 0.471, None),  # 5
    (56.2963, 0.276, (1.63351, 23.63)),
    (61.88797, 0.299, None),
    (-2.40715, 0.684, (1.54488, 54.87)),
    (-1.21226, 0.29, None),
    (1.84532, 0.304, (1.54488, 54.87)),  # 10
    (0.89212, 0.543, None),
    (INF, 0.3, (1.567, 37.8)),
    (INF, 0.592, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A16
    2: (0.2239382, 1.476936e-01, -3.4379181e+00, 3.4844638e+01, -2.2375318e+02, 9.8629164e+02, -3.0962065e+03, 7.0768253e+03, -1.1895545e+04, 1.4623955e+04, -1.2810692e+04, 7.5619701e+03, -2.686967e+03, 4.3251558e+02),
    3: (-31.969633, -6.7577039e-02, 6.750698e-01, -3.6020845e+00, 9.4740134e+00, -9.2589343e+00, -5.0411911e+00, 1.3297308e+01, -3.1052457e+00, 1.4110914e+01, -5.4343236e+01, 6.1815669e+01, -2.7949133e+01, 3.9630793e+00),
    4: (-342923.85, -1.7388224e-01, 8.8288068e-02, 9.8899174e+00, -9.0197588e+01, 4.4146033e+02, -1.4138485e+03, 3.2058297e+03, -5.3236621e+03, 6.4839431e+03, -5.6366232e+03, 3.2959257e+03, -1.1547508e+03, 1.8217753e+02),
    5: (1.1456799, -1.2960163e-01, 7.1198457e-01, -1.8572461e+00, 7.064637e-01, 7.9337903e+00, -1.5562453e+01, 7.1280284e+00, 6.8729246e-01, 1.1653908e+01, -1.5189378e+01, -2.7482032e+00, 9.8968019e+00, -3.063261e+00),
    6: (-1061301.4, 1.9854411e-01, -3.0223567e+00, 8.3961387e+00, -7.8935126e+00, -8.7602091e+00, 2.2644967e+01, -6.9200314e+00, -9.0517575e+00, -1.2091116e+01, 3.3453199e+01, -2.0927251e+01, 3.3932247e+00, 3.4684385e-01),
    7: (3091.5776, -5.6113096e-01, 3.9306516e+00, -2.5968409e+01, 1.1919409e+02, -3.9338151e+02, 9.4998866e+02, -1.6905292e+03, 2.2101219e+03, -2.0922955e+03, 1.3922632e+03, -6.1626292e+02, 1.628202e+02, -1.9481086e+01),
    8: (-8.7293059, -1.9665706e-01, 1.1370518e+00, -7.5575293e+00, 3.1986331e+01, -9.3136818e+01, 1.9616538e+02, -3.044485e+02, 3.4848844e+02, -2.9106109e+02, 1.7326064e+02, -7.0007964e+01, 1.7265353e+01, -1.9625134e+00),
    9: (-3.3554556, -2.5547863e-01, -1.2693155e-01, 4.2262628e+00, -1.8538962e+01, 4.8239087e+01, -8.7546986e+01, 1.1651632e+02, -1.1462411e+02, 8.2164319e+01, -4.1540747e+01, 1.3969325e+01, -2.7888914e+00, 2.4838195e-01),
    10: (-30.705313, -7.9044513e-02, -9.4923916e-01, 3.4406599e+00, -7.9821831e+00, 1.4357322e+01, -1.9322349e+01, 1.8942832e+01, -1.3378658e+01, 6.7106078e+00, -2.3250357e+00, 5.2826891e-01, -7.0915966e-02, 4.2837399e-03),
    11: (-3.5571129, -7.8505632e-01, 1.543473e+00, -2.1612642e+00, 3.2743071e+00, -4.9864005e+00, 6.0676893e+00, -5.3968044e+00, 3.4439035e+00, -1.5622284e+00, 4.9289457e-01, -1.0300595e-01, 1.2828788e-02, -7.2040756e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9664880B2/example-5")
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
