"""US9013812B2/example-1: wide-angle lens, 5 elements, 1.69 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.69 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.625, 0.55, (1.8042, 46.5)),  # 1
    (2.0, 1.371, None),
    (-4.201, 0.745, (1.5312, 56)),
    (74.434, 0.991, None),
    (0.0, 0.0, None),  # 5: stop
    (3.198, 2.698, (1.5312, 56)),
    (-2.532, 0.507, None),
    (4.706, 2.021, (1.7725, 49.6)),
    (-2.281, 0.5, (1.9229, 20.9)),
    (28.29, 0.3, None),  # 10
    (0.0, 0.5, (1.5163, 64.1)),
    (0.0, 1.476, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.1751, 6.768e-02, -1.157e-02, 3.337e-04, 2.697e-04, 2.538e-04, -1.105e-04, 1.049e-05),
    4: (0.0, 9.8e-02, -2.548e-02, 7.4e-02, -9.734e-02, 4.625e-02, 8.352e-03, -7.932e-03),
    6: (0.0, 4.279e-03, 1.224e-02, -1.018e-02, 2.64e-03, 0.0, 0.0, 0.0),
    7: (0.0, 8.042e-03, 6.357e-03, -2.012e-03, 6.52e-04, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6}  # number: front surface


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
