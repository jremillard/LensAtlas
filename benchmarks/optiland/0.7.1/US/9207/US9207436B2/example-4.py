"""US9207436B2/example-4: miniature camera lens, 5 elements, 4.019 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 4.019 / 2.4

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.205, None),  # 1: stop
    (1.44273, 0.663, (1.54488, 54.87)),
    (30.61574, 0.047, None),
    (13.34462, 0.281, (1.63351, 23.63)),
    (2.84036, 0.468, None),  # 5
    (-32.90528, 0.3, (1.61399, 25.48)),
    (13.02737, 0.273, None),
    (-2.41452, 0.702, (1.54488, 54.87)),
    (-1.04, 0.351, None),
    (-9.75011, 0.395, (1.54488, 54.87)),  # 10
    (2.46983, 0.557, None),
    (INF, 0.308, (1.567, 37.8)),
    (INF, 0.514, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A16
    2: (-1.025129599, -7.7483797e-02, 7.5839636e-01, -5.0547213e+00, 3.3883321e+01, -1.9348512e+02, 8.2139456e+02, -2.5139822e+03, 5.6018511e+03, -9.1744329e+03, 1.0988695e+04, -9.3793911e+03, 5.3946389e+03, -1.8677649e+03, 2.929648e+02),
    3: (-2056.9632, -1.3517343e-01, 6.4869594e-01, -1.1802514e+00, -1.2178931e+00, 8.0153271e+00, -8.9091898e+00, -4.4406342e+00, 1.1198507e+01, -1.5426975e+00, 1.0383227e+01, -4.0140457e+01, 4.3669715e+01, -1.925047e+01, 2.8096509e+00),
    4: (-13.28608, -6.1558626e-02, 1.6121805e-01, -3.8004262e-01, 8.7255396e+00, -7.7165532e+01, 3.6883599e+02, -1.1490553e+03, 2.5368858e+03, -4.1061098e+03, 4.8733371e+03, -4.1257663e+03, 2.3498585e+03, -8.0314591e+02, 1.2391292e+02),
    5: (-0.85021214, 5.3958015e-02, -4.411927e-01, 2.0506983e+00, -4.1090198e+00, 1.7788519e+00, 8.3403789e+00, -1.3960354e+01, 4.6850974e+00, 3.1861085e-01, 1.1112778e+01, -1.2673989e+01, -3.0853121e+00, 9.9270765e+00, -3.7573645e+00),
    6: (-8544113.5, -1.1423387e-01, 6.5897492e-01, -3.3971516e+00, 6.5944516e+00, -2.9439391e+00, -1.1496948e+01, 1.9358676e+01, -4.8117065e+00, -7.5709122e+00, -6.9118379e+00, 2.2199749e+01, -1.5208167e+01, 3.593663e+00, -1.868024e-01),
    7: (16.48038, 1.8668411e-02, -5.4001714e-01, 3.6071382e+00, -2.3007281e+01, 1.0246321e+02, -3.2832497e+02, 7.7187254e+02, -1.3383188e+03, 1.7046632e+03, -1.572136e+03, 1.0193678e+03, -4.3979067e+02, 1.1312791e+02, -1.3107072e+01),
    8: (-0.48968694, -7.68884e-02, 4.1128679e-02, 5.0566435e-01, -6.138026e+00, 2.7260121e+01, -7.7671428e+01, 1.5922368e+02, -2.4084471e+02, 2.6872889e+02, -2.186779e+02, 1.2681282e+02, -4.9959734e+01, 1.202989e+01, -1.3314366e+00),
    9: (-1.21197286, -1.5466354e-01, 3.9740014e-01, -8.3190323e-01, 3.9681151e+00, -1.5804993e+01, 4.0194855e+01, -7.1164288e+01, 9.2222865e+01, -8.8384906e+01, 6.1745498e+01, -3.041922e+01, 9.9691247e+00, -1.9420591e+00, 1.6896864e-01),
    10: (-2.9901188, -9.562572e-02, 4.0436516e-01, -1.1445096e+00, 2.9824088e+00, -6.7863016e+00, 1.1977779e+01, -1.5694918e+01, 1.4992222e+01, -1.0319961e+01, 5.0434429e+00, -1.7025919e+00, 3.768263e-01, -4.9153746e-02, 2.8643891e-03),
    11: (-1.39996638, 2.6231146e-01, -9.9188759e-01, 1.5142866e+00, -1.9405733e+00, 2.809033e+00, -4.1561288e+00, 4.9289611e+00, -4.2717352e+00, 2.6560398e+00, -1.1739827e+00, 3.6091529e-01, -7.3491893e-02, 8.9156079e-03, -4.8696699e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US9207436B2/example-4")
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
