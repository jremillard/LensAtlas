"""US10031317B2/embodiment-1: miniature camera lens, 3 elements, 6.2 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.2 / 2.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.585, None),  # 1: stop
    (1.525, 0.727, (1.535, 55.7)),
    (13.991, 0.112, None),
    (11.28, 0.908, (1.65, 21.4)),
    (2.214, 1.187, None),  # 5
    (-2.163, 0.726, (1.65, 21.4)),
    (-2.636, 0.5, None),
    (0.0, 0.32, (1.517, 64.2)),
    (0.0, 1.411, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.82205, 1.6956e-02, 3.3935e-02, -4.4661e-02, 3.3323e-02, -7.8128e-03, 0.0),
    3: (50.845, 2.5999e-03, -9.0941e-03, 2.7311e-03, 1.4068e-02, -8.3165e-03, 0.0),
    4: (43.548, 1.6154e-03, 5.5083e-03, -1.672e-02, 2.6529e-02, -1.3024e-02, 0.0),
    5: (-63.22, 7.1906e-01, -2.4242e+00, 6.9441e+00, -1.1589e+01, 1.032e+01, -3.6147e+00),
    6: (2.1877, -2.8926e-02, -6.1637e-02, 1.5025e-01, -1.7933e-01, 8.9214e-02, -2.5449e-04),
    7: (0.33979, -2.3707e-02, -2.692e-02, 3.6546e-02, -2.9948e-02, 1.1174e-02, -1.5638e-03),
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
