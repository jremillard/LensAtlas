"""US9176305B2/example-4: camera lens, 6 elements, 4.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.51 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (20.0009, 2.0, (1.58913, 61.1)),  # 1
    (3.0802, 1.3501, None),
    (10.3557, 2.5, (1.883, 40.8)),
    (-21.1175, 0.25, None),
    (0.0, 0.7, None),  # 5: stop
    (-10.0005, 0.8, (1.61396, 25.5)),
    (8.485, 0.5, None),
    (15.0, 2.9, (1.58313, 59.4)),
    (-3.9107, 0.15, None),
    (5.9838, 2.85, (1.53389, 56)),  # 10
    (-8.9971, 1.0, None),
    (-6.428, 0.8, (1.92286, 18.9)),
    (-69.4406, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.3041, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    6: (-1.0, 3.5228903e-02, -5.0649592e-02, 3.3223498e-02, -1.0945215e-02, 1.5611772e-03, -1.0983154e-04),
    7: (-1.0, 1.9223681e-02, -1.8824806e-02, 7.4831328e-03, 1.2645651e-03, -1.2159414e-03, 1.6730126e-04),
    10: (-1.0, -4.769972e-03, 4.9818854e-03, -2.3953677e-03, 2.6571937e-04, 7.941571e-05, -1.5614975e-05),
    11: (-1.0, 3.7138444e-03, -3.1439772e-03, 5.8452577e-04, -3.3455683e-04, 1.0830034e-04, -9.0017241e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
