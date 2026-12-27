"""US10495850B2/embodiment-4: miniature camera lens, 6 elements, 4.36 mm, f/2.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.36 / 2.65

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.5, 0.6, (1.639, 44.9)),  # 1
    (3.138, 1.998, None),
    (4.36, 2.437, (1.788, 47.4)),
    (196.078, 0.107, None),
    (0.0, 0.134, None),  # 5: stop
    (6.614, 0.4, (1.642, 22.5)),
    (2.574, 0.152, None),
    (4.31, 1.741, (1.534, 55.9)),
    (-2.264, 0.04, None),
    (2.577, 0.472, (1.582, 30.2)),  # 10
    (1.897, 1.369, None),
    (5.642, 0.46, (1.614, 26)),
    (2.264, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.494, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-47.935, -4.8062e-02, 2.4774e-02, -1.4573e-02, 0.0, 0.0, 0.0, 0.0),
    7: (-1.4256, -7.4393e-02, 3.0634e-02, -1.1959e-03, -4.6551e-03, 8.6768e-04, 0.0, 0.0),
    8: (-40.853, 4.1473e-02, -4.9128e-02, 3.6761e-02, -1.2082e-02, 1.538e-03, 0.0, 0.0),
    9: (-0.6993, -1.2021e-02, 4.0211e-03, -3.0148e-03, 1.5656e-03, -6.1363e-04, 1.4056e-04, 0.0),
    10: (-9.6228, 2.1352e-02, -3.2636e-02, 1.4766e-02, -4.8618e-03, 9.167e-04, -7.3857e-05, 0.0),
    11: (-1.8057, -1.6748e-02, -4.1751e-03, 2.4917e-03, -6.4727e-04, 1.1042e-04, -1.1392e-05, 5.0632e-07),
    12: (-6.3417, -1.078e-01, 3.6858e-02, -9.7559e-03, 1.9556e-03, -2.3786e-04, 1.5234e-05, -3.9572e-07),
    13: (-7.943, -5.6928e-02, 1.7816e-02, -4.3534e-03, 7.204e-04, -7.5227e-05, 4.4445e-06, -1.1047e-07),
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
