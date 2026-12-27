"""US10073247B2/table-12: wide-angle lens, 6 elements, 1.94 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.94 / 1.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (35.106, 1.0, (1.816, 23.8)),  # 1
    (3.119, 3.34, None),
    (3.484, 0.65, (1.616, 23.5)),
    (2.904, 1.19, None),
    (0.0, 2.2, (1.816, 23.8)),  # 5
    (-3.729, -0.39, None),
    (0.0, 0.49, None),  # 7: stop
    (6.784, 3.24, (1.737, 26.5)),
    (-3.288, 0.01, (1.501, 38.8)),
    (-3.286, 0.6, (1.816, 23.8)),  # 10
    (-23.297, 1.0, None),
    (0.0, 0.4, (1.508, 64.2)),
    (0.0, 1.265, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.14115, -3.684e-03, -6.9874e-03, 7.6294e-04, -1.4676e-04),
    4: (0.38986, 4.5706e-03, -7.6085e-03, 3.1703e-04, 3.4198e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 6: 10}  # number: front surface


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
