"""US9423594B2/example-8: miniature camera lens, 6 elements, 2.88 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 3
EPD = 2.88 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (-1.7949, 0.37, (1.53385, 53.84)),  # 1
    (-2.3757, 0.07, None),
    (INF, 0.0, None),  # 3: stop
    (2.9491, 0.99, (1.53385, 53.84)),
    (-0.9491, 0.08, None),  # 5
    (-1.5233, 0.3, (1.63351, 23.63)),
    (-70.2251, 0.83, None),
    (-0.7297, 0.46, (1.53385, 53.84)),
    (-0.9768, 0.07, None),
    (4.3233, 0.5, (1.53385, 53.84)),  # 10
    (3.5045, 0.07, None),
    (1.0752, 0.61, (1.53385, 53.84)),
    (1.3535, 0.4, None),
    (INF, 0.15, (1.51633, 64.14)),
    (INF, 0.47, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-1.74819584, 4.5677963e-03, 5.2987912e-03, -3.7187538e-04, 1.8376162e-03, 1.1427455e-03, -2.6545576e-02, 2.0851816e-02, 1.0622765e-02),
    2: (-1.39872107, 2.6372508e-03, -2.4931391e-03, 6.5322285e-03, 1.6592532e-02, -4.8912688e-02, 1.0233375e-01, -1.7829243e-01, 1.8934874e-01),
    4: (-23.716976, -2.7989875e-02, 2.314914e-01, -5.1417942e-01, 4.34669e-01, -1.0611079e-01, -5.3041109e-01, 5.4304347e-01, -1.0225457e-01),
    5: (-0.35232161, 2.0318041e-01, -2.918138e-02, 1.1850423e-01, -2.2908833e-01, -1.001047e-01, 7.0646755e-02, -1.0091471e-01, 2.518536e-01),
    6: (-6.1007328, 1.6265245e-01, -1.8830803e-01, 8.9482095e-02, -3.2192837e-01, -1.3868517e-01, 2.6422129e-01, -2.331743e-02, 9.6985768e-02),
    7: (-9.2588102, 2.5501972e-02, -9.1779694e-02, 4.3345154e-01, -9.9439338e-01, 8.6460156e-01, -2.4786602e-01, -2.9041788e-02, 6.5951084e-03),
    8: (-1.07256874, -2.2709486e-01, 1.1139688e+00, -3.1335697e+00, 5.095822e+00, -4.2054241e+00, 1.2429345e+00, 4.5887288e-01, -2.8840731e-01),
    9: (-0.78966262, -2.4030932e-01, 7.9655074e-01, -1.7657084e+00, 1.9882854e+00, -9.780057e-01, -6.9431572e-02, 2.7057923e-01, -6.3040835e-02),
    10: (-0.62690479, 9.5133168e-02, -6.8424333e-02, -1.9400291e-02, -2.1842213e-03, 5.5357945e-04, 7.6330734e-04, 1.9714675e-04, -7.9998275e-04),
    11: (-0.25556421, 1.871599e-02, -3.2830275e-02, -5.2820515e-03, -3.4058711e-03, -1.0919924e-03, -3.5535189e-04, 6.0525316e-05, 2.4556044e-04),
    12: (-1.44339551, 3.2082013e-02, -5.2862005e-01, 4.7124758e-01, -1.3986873e-01, -4.1082607e-02, 4.2397918e-02, -1.132069e-02, 1.037017e-03),
    13: (-8.3682322, 1.3617212e-01, -2.5863312e-01, 1.1924014e-01, 3.0578214e-02, -5.9958876e-02, 2.757297e-02, -5.609617e-03, 4.1897646e-04),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9423594B2/example-8")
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
