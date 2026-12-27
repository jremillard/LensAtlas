"""US9753254B2/embodiment-7: miniature camera lens, 4 elements, 5.98 mm, f/2.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.98 / 2.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.681, 0.669, (1.544, 55.9)),  # 1
    (44.326, 0.124, None),
    (0.0, 0.035, None),  # 3: stop
    (-2.39, 0.25, (1.65, 21.4)),
    (-9.554, 0.825, None),  # 5
    (-9.923, 0.435, (1.583, 30.2)),
    (-3.381, 1.833, None),
    (-3.106, 0.287, (1.544, 55.9)),
    (13.33, 0.329, None),
    (0.0, 0.52, (1.517, 64.2)),  # 10
    (0.0, 0.598, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.0568, 3.2176e-02, 3.8264e-03, -6.936e-04, 2.5023e-03, -1.6823e-03, 0.0),
    2: (90.0, 5.7163e-02, -1.2024e-02, -1.9149e-02, 5.2255e-03, 2.458e-03, 0.0),
    4: (-7.6638, 3.2168e-01, -3.2787e-01, 2.6446e-01, -1.4723e-01, 4.0998e-02, 0.0),
    5: (3.5, 3.6899e-01, -2.6372e-01, 1.9476e-01, -5.9266e-02, -3.7892e-03, 1.2019e-02),
    6: (2.3262, 1.3095e-02, -3.3437e-02, 1.2089e-02, -3.5038e-03, 5.096e-03, -4.4134e-03),
    7: (2.8531, -2.5111e-03, -1.3837e-02, -2.0809e-03, 2.6804e-03, 1.6294e-03, -2.4673e-03),
    8: (-4.5432, -1.8567e-01, 7.6961e-02, -2.3167e-02, -2.7796e-03, 7.4639e-03, -2.4913e-03),
    9: (76.497, -1.3895e-01, 8.0416e-02, -2.9361e-02, 3.6932e-03, 1.7858e-03, -6.4015e-04),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
