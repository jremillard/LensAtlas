"""US12372746B2/embodiment-2: wide-angle lens, 5 elements, 2.33 mm, f/2.4. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 1
EPD = 2.33 / 2.4
HALF_FIELD = 52.0

ROWS = [  # radius, thickness, (index, Abbe number)
    (INF, -0.09, None),  # 1: stop
    (1.199, 0.234, (1.545, 56.1)),
    (2.2907, 0.169, None),
    (-144.1372, 0.279, (1.534, 56)),
    (-2.4022, 0.242, None),  # 5
    (-0.9938, 0.16, (1.686, 18.4)),
    (-1.3152, -0.146, None),
    (INF, 0.206, None),
    (-4.039, 0.214, (1.562, 44.6)),
    (-13.1295, 0.27, None),  # 10
    (0.5973, 0.426, (1.544, 56)),
    (0.5952, 0.466, None),
    (INF, 0.21, (1.517, 64.2)),
    (INF, 0.408, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    2: (2.25661, -3.87478815e-01, 3.50572899e+00, -4.3783775e+01, 2.42318659e+02, -6.76257857e+02, 7.02757503e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (9.0287, -1.62758165e-01, -1.10988613e+00, 4.052947e+00, -3.86560513e+01, 1.35789282e+02, -2.13769135e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-90.0, -1.42956339e-01, -2.24643308e+00, 9.14396111e+00, -3.96696557e+01, 4.76453205e+01, 4.66931064e+00, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (1.56986, -2.22874175e-01, -1.89844357e+00, 9.04332515e+00, -3.84783845e+01, 7.50699177e+01, -4.86719489e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.638329, -7.46122287e-01, -1.34956478e-01, -6.33982431e+00, 5.51599697e+01, -9.56197897e+01, -1.02256722e+01, 1.29227448e+02, -7.08574648e+01, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-2.47223, 1.05385425e+00, -1.202851e+01, 4.8339909e+01, -1.43634917e+02, 3.62355981e+02, -6.23150217e+02, 6.08125799e+02, -2.8165208e+02, 3.98005048e+01, 0.0, 0.0, 0.0, 0.0),
    9: (-7.61662, 2.29313599e+00, -8.49099693e+00, 2.54552356e+01, -7.63066375e+01, 1.84428956e+02, -3.12991915e+02, 3.57410912e+02, -2.67518561e+02, 1.25167026e+02, -3.30140903e+01, 3.72467356e+00, 0.0, 0.0),
    10: (71.1681, -1.29604146e+00, 1.34171697e+01, -4.47718226e+01, 6.38821059e+01, 9.3846862e+00, -2.03069396e+02, 3.9693269e+02, -4.31728168e+02, 3.01911628e+02, -1.39028036e+02, 4.0916679e+01, -6.9950807e+00, 5.29369079e-01),
    11: (-3.49286, -5.99225089e-01, 9.75249239e-01, -1.13611578e+00, 8.54240101e-01, -4.41417772e-01, 1.6507252e-01, -4.33991878e-02, 6.89042032e-03, -2.96005519e-04, -1.04958576e-04, 1.93605488e-05, -1.05099009e-06, 0.0),
    12: (-2.15445, -7.66109186e-01, 1.38264149e+00, -1.84188267e+00, 1.80428569e+00, -1.33140044e+00, 7.50368864e-01, -3.2470534e-01, 1.07189452e-01, -2.64200718e-02, 4.67285796e-03, -5.55303049e-04, 3.93798964e-05, -1.25109714e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, angle=0.0, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12372746B2/embodiment-2")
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
