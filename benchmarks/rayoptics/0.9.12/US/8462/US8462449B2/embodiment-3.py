"""US8462449B2/embodiment-3: miniature camera lens, 3 elements, 4.39 mm, f/2.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.39 / 2.95

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.135, None),  # 1: stop
    (1.76061, 0.635, (1.517, 64.2)),
    (11.8343, 0.711, None),
    (-0.52559, 0.291, (1.634, 23.8)),
    (-0.80534, 0.05, None),  # 5
    (3.8689, 1.443, (1.544, 55.9)),
    (-5.0599, 1.1, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 1.271, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-9.14103, 1.63739e-01, -1.79024e-01, 1.31365e-01, -9.63247e-02, 9.24424e-03),
    3: (134.758, -7.78227e-02, -2.075e-01, 2.02061e-01, -1.82592e-01, 0.0),
    4: (-1.21765, 8.75891e-02, -6.34442e-02, 3.8766e-01, -1.01609e-01, -2.12892e-01),
    5: (-1.35828, -4.93372e-02, 3.1529e-01, -7.49957e-02, 3.97755e-02, -3.76869e-02),
    6: (-74.5242, -1.25879e-02, 5.16175e-03, -1.44615e-03, 2.93241e-04, -3.51199e-05),
    7: (-1.0, -1.33268e-02, 3.17506e-04, 6.33543e-05, -5.10778e-05, 1.07695e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6}  # number: front surface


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
