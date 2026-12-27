"""US7660049B2/embodiment-2: miniature camera lens, 4 elements, 3.88 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.88 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.023, None),  # 1: stop
    (2.77018, 0.45, (1.543, 60.3)),
    (1.47571, 0.315, None),
    (1.63115, 1.6, (1.543, 60.3)),
    (-1.17569, 0.311, None),  # 5
    (-0.60742, 0.844, (1.583, 30.2)),
    (-2.30829, 0.07, None),
    (2.06716, 1.6, (1.53, 55.8)),
    (9.7891, 0.2, None),
    (0.0, 0.3, (1.517, 64.1)),  # 10
    (0.0, 0.2, None),
    (0.0, 0.46, (1.517, 64.1)),
    (0.0, 0.544, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-23.7038, 1.47536e-02, -6.6091e-02, 1.34208e-01, -1.23247e-01, 0.0),
    3: (-7.47166, -1.84773e-03, -4.46794e-02, 8.63422e-02, -5.4914e-02, 0.0),
    4: (-3.73352, -2.92589e-02, 3.66751e-02, -4.30011e-02, 2.309245e-02, -4.24698e-03),
    5: (-0.794688, 4.70838e-02, 9.23417e-03, -1.45041e-02, 4.71118e-03, 0.0),
    6: (-1.64956, 1.23117e-01, -5.30891e-02, -1.07191e-04, 1.17912e-02, 0.0),
    7: (-4.6896, 7.56804e-02, -2.31918e-02, 6.67447e-03, -1.33137e-03, 0.0),
    8: (-6.7911, 1.68079e-04, -6.8625e-03, 1.76015e-03, -3.60373e-04, 0.0),
    9: (19.3021, 8.4949e-03, -6.94995e-03, 6.35681e-04, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
