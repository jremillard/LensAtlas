"""US9036277B2/example-1: wide-angle lens, 5 elements, 2.32 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 2.32 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (26.566, 0.6, (1.535, 56.1)),  # 1
    (3.109, 1.272, None),
    (4.375, 0.6, (1.535, 56.1)),
    (1.806, 1.957, None),
    (3.396, 1.316, (1.535, 56.1)),  # 5
    (-4.285, 0.877, None),  # 6: stop
    (3.485, 1.6, (1.535, 56.1)),
    (-1.888, 0.1, None),
    (-1.747, 0.35, (1.634, 23.9)),
    (-14.142, 0.7, None),  # 10
    (0.0, 0.7, (1.517, 64.1)),
    (0.0, 1.484, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (0.0, -3.355e-04, 1.813e-05),
    2: (0.0, 4.435e-03, 1.144e-03),
    3: (0.0, -4.839e-02, 3.532e-03),
    4: (0.0, -7.57e-02, 5.541e-03),
    5: (0.0, -1.551e-02, -2.427e-03),
    6: (0.0, -2.195e-02, 1.849e-03),
    7: (0.0, -2.487e-02, -2.233e-03),
    8: (0.0, 1.784e-02, 2.153e-03),
    9: (0.0, 4.608e-02, -3.862e-04),
    10: (0.0, 2.056e-02, -6.426e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9}  # number: front surface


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
