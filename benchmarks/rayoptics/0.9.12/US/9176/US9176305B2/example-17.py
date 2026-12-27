"""US9176305B2/example-17: camera lens, 6 elements, 4.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.1081, 1.75, (1.58913, 61.1)),  # 1
    (3.2171, 1.5, None),
    (16.2238, 2.5, (1.883, 40.8)),
    (-28.5694, 0.95, None),
    (-20.9426, 0.8, (1.61396, 25.5)),  # 5
    (5.4512, 0.25, None),
    (0.0, 0.25, None),  # 7: stop
    (28.8034, 2.9, (1.58313, 59.4)),
    (-3.8918, 0.15, None),
    (4.5559, 3.0, (1.53389, 56)),  # 10
    (-6.6767, 1.0, None),
    (-4.9723, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.0784, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, 3.0669869e-02, -8.8938432e-02, 9.2339788e-02, -5.8744845e-02, 1.9886508e-02, -2.8094543e-03),
    6: (-1.0, 5.0822352e-03, -1.8931229e-02, 5.8451331e-03, 2.3804051e-03, -1.8823789e-03, 3.7914861e-04),
    10: (-1.0, -1.253004e-03, 2.5128402e-03, -1.3777984e-03, 6.827877e-04, -1.663124e-04, 2.072731e-05),
    11: (-1.0, 7.9354727e-03, -8.43177e-03, 4.9406498e-03, -1.7127414e-03, 3.4495859e-04, -2.6376292e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
