"""US8570667B2/table-16: miniature camera lens, 3 elements, 4.24 mm, f/3.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.24 / 3.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (-31.1868, 1.501, (1.544, 55.9)),
    (-1.59952, 0.912, None),
    (-0.50644, 0.375, (1.65, 21.4)),
    (-1.00725, 0.091, None),  # 5
    (2.29113, 1.188, (1.535, 56.3)),
    (-4.9891, 1.4, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.458, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0, -5.51006e-02, 8.51228e-02, -3.80836e-01, 9.9066e-01, -1.79781e+00, 1.39897e+00, 0.0),
    3: (-0.784675, -2.11054e-02, 2.08105e-03, -5.36799e-03, -8.8522e-03, 5.3488e-02, -5.96796e-02, 1.90549e-02),
    4: (-1.72288, -3.94183e-02, 3.30362e-02, 1.15165e-02, -6.76899e-03, -4.09736e-03, -6.18774e-06, 0.0),
    5: (-2.91791, -2.05621e-02, 1.04038e-02, -3.81563e-03, 3.97959e-04, 2.16682e-04, -1.75522e-04, 0.0),
    6: (-14.4191, 1.06597e-02, -1.3082e-03, -3.05861e-04, -1.87208e-04, 1.47549e-05, -4.23196e-07, 0.0),
    7: (0.0, 4.60264e-02, -3.47428e-03, -4.00153e-04, -2.18625e-04, 5.70965e-05, -3.21434e-06, 0.0),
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
