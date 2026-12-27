"""US12693502B2/embodiment-7: miniature camera lens, 8 elements, 5.37 mm, f/2.23. Optiland 0.7.1.

Written by a program from lens.md, not by hand.
"""

import json

import numpy as np
from optiland.materials import AbbeMaterial
from optiland.optic import Optic

INF = np.inf
WAVELENGTH = 0.5876  # um
STOP = 8
EPD = 5.37 / 2.23

ROWS = [  # radius, thickness, (index, Abbe number)
    (14.18, 0.9, (1.729, 54.7)),  # 1
    (4.563, 2.73, None),
    (5.1637, 2.877, (1.743, 49.2)),
    (-32.4788, 0.345, None),
    (INF, -0.045, None),  # 5
    (7.8785, 0.438, (1.544, 56)),
    (8.5714, 0.16, None),
    (INF, 0.23, None),  # 8: stop
    (62.7323, 0.4, (1.639, 23.5)),
    (3.4092, 0.295, None),  # 10
    (INF, -0.264, None),
    (3.428, 1.198, (1.544, 56)),
    (-6.9043, 1.004, None),
    (9.8522, 0.656, (1.587, 28.3)),
    (7.4961, 0.548, None),  # 15
    (4.3729, 0.95, (1.566, 37.4)),
    (8.6685, 0.762, None),
    (6.157, 0.55, (1.587, 28.3)),
    (2.5204, 0.45, None),
    (INF, 0.21, (1.517, 64.2)),  # 20
    (INF, 0.438, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    6: (0.0, -1.2040481e-02, 1.1210164e-03, -3.0459826e-04, 1.3181006e-04, -2.6726559e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -1.7203449e-02, 1.9833975e-03, 8.9735253e-05, -1.7177608e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -3.106162e-02, 2.6048644e-02, -3.3627931e-02, 3.6694688e-02, -2.9809263e-02, 1.5751938e-02, -4.7389648e-03, 6.0641263e-04, 0.0, 0.0, 0.0, 0.0),
    10: (2.14783, -7.9408364e-02, 7.2581623e-02, -6.3078332e-02, 3.4877568e-02, -1.1978064e-02, 2.2944488e-03, -1.9637538e-04, 1.5999825e-06, 0.0, 0.0, 0.0, 0.0),
    12: (-15.6859, -1.1662686e-02, 4.0199279e-02, -4.3060741e-02, 2.6594477e-02, -1.0076051e-02, 2.2999663e-03, -2.8992878e-04, 1.5436164e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-1.0, -1.0154756e-02, 1.4978502e-03, -1.4513693e-03, 6.8397735e-04, -2.0635362e-04, 3.7405744e-05, -2.962872e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (0.0, -2.7445413e-02, 7.4538897e-03, -5.7195402e-03, 2.776625e-03, -9.2230568e-04, 1.8662587e-04, -2.0270411e-05, 9.0069945e-07, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -3.8156401e-02, 9.7657803e-03, -4.2742985e-03, 1.3498225e-03, -2.9646118e-04, 4.2987936e-05, -3.4533325e-06, 1.1954771e-07, -6.6040222e-10, 0.0, 0.0, 0.0),
    16: (0.0, -1.8367763e-02, 3.6399941e-04, 7.0588056e-04, -1.1767108e-03, 7.3384467e-04, -2.6477865e-04, 5.8876667e-05, -8.1069154e-06, 6.7094984e-07, -3.0497788e-08, 5.8373286e-10, 0.0),
    17: (0.0, 1.6042072e-03, -1.5225296e-03, -8.8622267e-04, 6.8986416e-04, -2.2004119e-04, 4.123695e-05, -4.9382269e-06, 3.8237937e-07, -1.8478702e-08, 5.0452346e-10, -5.9115425e-12, 0.0),
    18: (0.0, -5.6988732e-02, 9.5437334e-03, -2.6515798e-03, 9.1678086e-04, -1.7346604e-04, 1.6128027e-05, -5.4547596e-07, -1.630105e-08, 9.2369722e-10, 8.6271486e-11, -6.6781926e-12, 1.2784064e-13),
    19: (-1.0, -5.9123274e-02, 1.1471046e-02, -1.867206e-03, 1.9874297e-04, -2.0765865e-06, -3.0150919e-06, 4.9452906e-07, -4.1298455e-08, 2.0767574e-09, -6.3515622e-11, 1.0926961e-12, -8.1340339e-15),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 12, 6: 14, 7: 16, 8: 18}  # number: front surface


def value(x):
    return float(np.ravel(x)[0])


def build(table, epd, first=1, stop=STOP):
    """Surfaces of the lens from number `first` on."""
    lens = Optic("US12693502B2/embodiment-7")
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
