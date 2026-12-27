"""US9383553B2/example-6: miniature camera lens, 7 elements, 6.746 mm. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 5
EPD = 6.746 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius, thickness, (index, Abbe number)
    (3.45989, 1.031, (1.6893, 53.08)),  # 1
    (11.09136, 0.15, None),
    (11.47051, 0.5, (1.63351, 23.63)),
    (5.79049, 0.219, None),
    (INF, 0.185, None),  # 5: stop
    (115.37069, 0.89, (1.54492, 55.89)),
    (-13.40788, 0.323, None),
    (-11.20166, 0.702, (1.63351, 23.63)),
    (-135.08261, 0.383, None),
    (51.32833, 1.69, (1.54492, 55.89)),  # 10
    (-3.70074, 0.15, None),
    (8.08484, 0.564, (1.63351, 23.63)),
    (7.24874, 0.485, None),
    (8.77574, 0.703, (1.54492, 55.89)),
    (2.12825, 0.612, None),  # 15
    (INF, 0.25, (1.51633, 64.14)),
    (INF, 0.415, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    1: (-5.8368401, -2.1014077e-03, 2.9342275e-02, -2.5803454e-02, 3.6404014e-02, -3.5332599e-02, 2.0231103e-02, -6.2023212e-03, 8.1468239e-04),
    2: (18.08022, 4.6292e-03, -3.6339211e-02, 5.7048489e-02, -7.9403184e-02, 8.3234128e-02, -5.1754612e-02, 1.7056043e-02, -2.3149815e-03),
    3: (0.0942141, 1.9967261e-03, -4.2763279e-02, 2.9031607e-02, -4.3135174e-02, 7.5128106e-02, -6.0056054e-02, 2.2349847e-02, -3.2068318e-03),
    4: (-5.0808003, 1.7506146e-02, -1.045903e-01, 1.9890592e-01, -2.8843756e-01, 2.7914485e-01, -1.595047e-01, 4.8331868e-02, -5.8321353e-03),
    6: (-50.822312, 2.7718838e-03, -3.7901553e-02, 3.544862e-02, -4.3502842e-02, 2.881124e-02, -9.742072e-03, 1.2993289e-03, -7.1518814e-05),
    7: (41.69104, -1.7023759e-02, 7.45135e-02, -2.8447255e-01, 4.6394811e-01, -4.5065901e-01, 2.5520756e-01, -7.7840615e-02, 9.9282514e-03),
    8: (-8.0747223, -6.110535e-03, -1.3762225e-02, -4.7399145e-02, 4.8129992e-02, -2.6596096e-02, 4.2769923e-03, 1.1632255e-03, -8.4867877e-05),
    9: (-35.608394, -7.8350502e-03, 5.2043951e-03, -5.9435497e-02, 7.6297012e-02, -5.8243399e-02, 2.5862672e-02, -6.2628825e-03, 7.0296433e-04),
    10: (-50.066254, 7.9401532e-03, -2.1615024e-02, 2.2331451e-02, -1.0692988e-02, 2.3226596e-03, -8.0673769e-04, 3.8151208e-04, -6.0953368e-05),
    11: (0.0, -2.0903089e-02, -4.7034744e-03, 1.7032423e-02, -1.6025573e-03, -1.8925385e-03, 2.8011794e-04, 1.221147e-04, -2.4511306e-05),
    12: (0.0, -3.1130882e-02, -9.0163515e-03, 6.407159e-03, 3.2529212e-04, -2.1300803e-03, 3.3198161e-04, 1.3030573e-04, -2.6320329e-05),
    13: (0.8259306, -2.1243312e-02, 4.0208003e-03, -6.5226056e-03, -3.8415136e-05, 6.9467044e-04, -7.8486154e-05, -1.3849288e-05, 2.1973327e-06),
    14: (-0.928731667, 2.8048318e-03, -1.0561402e-01, 5.1563721e-02, -3.945847e-03, -2.9467692e-03, 8.7894252e-04, -9.1646283e-05, 3.0636557e-06),
    15: (-5.4420862, 3.4889217e-03, -5.8913786e-02, 3.4421053e-02, -6.2756886e-03, -8.1413176e-04, 5.3072855e-04, -8.5992598e-05, 5.0308194e-06),
}  # fmt: skip


def value(x):
    return float(np.ravel(x)[0])


lens = Optic("US9383553B2/example-6")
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = paraxial_focus(lens) + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
print(json.dumps(out))
