"""US9176305B2/example-19: camera lens, 6 elements, 4.21 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.21 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.8779, 1.75, (1.713, 53.9)),  # 1
    (3.3964, 1.5, None),
    (9.4875, 2.5, (1.755, 52.3)),
    (-19.1241, 0.95, None),
    (33.9076, 0.8, (1.61396, 25.5)),  # 5
    (4.813, 0.25, None),
    (0.0, 0.25, None),  # 7: stop
    (76.0495, 2.9, (1.58313, 59.4)),
    (-4.2338, 0.15, None),
    (4.4704, 3.0, (1.53389, 56)),  # 10
    (-6.5586, 1.0, None),
    (-4.5889, 0.7, (1.92286, 18.9)),
    (-35.0, 1.5, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 1.078, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, 3.1393128e-02, -8.6960673e-02, 9.1434536e-02, -5.9009652e-02, 1.9953415e-02, -2.7353426e-03),
    6: (-1.0, 6.519193e-03, -1.9952509e-02, 5.2779971e-03, 2.185822e-03, -1.8920639e-03, 4.1913551e-04),
    10: (-1.0, -1.3732364e-03, 2.8895238e-03, -1.3324877e-03, 6.8770942e-04, -1.6582422e-04, 2.0886941e-05),
    11: (-1.0, 8.3254704e-03, -8.4463389e-03, 4.9965045e-03, -1.6934405e-03, 3.4607803e-04, -2.8861121e-05),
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
