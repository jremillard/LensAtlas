"""US10739557B2/example-2: camera lens, 10 elements, 18.627 mm, f/2.07. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 18.627 / 2.07

ROWS = [  # radius, thickness, (index, Abbe number)
    (38.06788, 1.988, (1.5168, 64.2)),  # 1
    (14.2069, 5.934, None),
    (39.55777, 1.691, (1.497, 81.61)),
    (15.67577, 9.992, None),
    (22.70448, 4.306, (1.883, 40.76)),  # 5
    (-21.54851, 1.238, (1.75211, 25.05)),
    (-70.96819, 3.514, None),
    (INF, 2.219, None),  # 8: stop
    (-19.61047, 0.898, (1.60342, 38.03)),
    (11.14175, 4.25, (1.64, 60.08)),  # 10
    (-43.93048, 0.578, None),
    (-719.59768, 3.393, (1.7645, 49.1)),
    (-14.90235, 2.154, None),
    (-8.78969, 1.906, (1.8061, 40.73)),
    (-13.8378, 3.958, None),  # 15
    (-30.14759, 1.898, (1.84666, 23.78)),
    (124.85824, 0.132, None),
    (64.762, 5.05, (1.8515, 40.78)),
    (-29.32555, 8.0, None),
    (INF, 2.8, (1.5168, 64.2)),  # 20
    (INF, 2.693, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    12: (-1.0, 4.9559277e-04, -5.930694e-04, 2.2240816e-04, -1.7321939e-05, -3.1437967e-05, 1.1305927e-05, 7.2750776e-07, -1.0859241e-06, 1.0456371e-07, 4.7516721e-08, -9.25397e-09, -8.6614756e-10, 3.0472556e-10, 1.185147e-12, -5.0141882e-12, 2.1851128e-13, 3.1308246e-14, -2.2040173e-15),
    13: (-1.0, -1.0416337e-04, 1.3870281e-04, -1.7143128e-04, 7.9668894e-05, -4.5201255e-06, -1.5317544e-05, 9.4766236e-06, -3.7036848e-06, 1.3391887e-06, -4.4634727e-07, 1.1736222e-07, -2.2739213e-08, 3.2757122e-09, -3.6192125e-10, 3.0560721e-11, -1.8006678e-12, 5.9847929e-14, -6.7011362e-16),
    14: (-1.0, -6.0564423e-05, 7.3532026e-04, 1.760138e-04, -1.2269413e-04, 3.3437465e-05, -1.6296313e-07, -2.550472e-06, 6.8715294e-07, -7.4594054e-08, 7.0671981e-09, -2.7632889e-09, 7.0692737e-10, -8.6496388e-11, 4.9975128e-12, -1.221246e-13, 7.772529e-15, -9.9911079e-16, 3.7621798e-17),
    15: (-1.0, 8.4238914e-04, -2.9024247e-04, 5.457766e-04, -1.3091175e-04, -1.5469751e-05, 1.6882054e-05, -4.0287859e-06, 5.2790409e-07, -1.3678808e-07, 5.1153129e-08, -1.1067341e-08, 1.3558797e-09, -1.0740143e-10, 8.0807111e-12, -6.8825761e-13, 3.6705975e-14, -3.5355871e-16, -2.8476561e-17),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US10739557B2/example-2")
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
# From surface 19, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[18:-1])
)
print(json.dumps(out))
