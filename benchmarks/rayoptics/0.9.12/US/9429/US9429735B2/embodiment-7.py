"""US9429735B2/embodiment-7: miniature camera lens, 4 elements, 6.38 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 6.38 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.131, None),  # 1: stop
    (3.755, 1.504, (1.544, 55.9)),
    (-9.509, 0.792, None),
    (-2.981, 1.087, (1.639, 23.5)),
    (-86.598, 0.609, None),  # 5
    (9.924, 2.0, (1.544, 55.9)),
    (-1.752, 0.29, None),
    (5.048, 0.662, (1.535, 55.7)),
    (1.255, 1.0, None),
    (0.0, 0.4, (1.517, 64.2)),  # 10
    (0.0, 0.902, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.178, 2.3566e-03, -3.0326e-03, 1.4407e-03, -6.0138e-04, 0.0, 0.0),
    3: (-62.896, -1.836e-02, -1.4075e-03, -1.2673e-03, 1.51e-04, 0.0, 0.0),
    4: (0.0, -1.637e-02, -3.6153e-03, -2.9844e-03, 1.3225e-03, 1.3562e-04, -5.2672e-05),
    5: (-99.0, -1.0029e-02, -3.6147e-03, 1.4576e-03, -2.5421e-04, 9.239e-05, -1.3321e-05),
    6: (14.435, -4.0125e-03, -4.4323e-03, 1.4871e-03, -2.4325e-04, 4.5062e-05, -4.2603e-06),
    7: (-2.2302, 1.0023e-02, -4.9053e-03, 6.7198e-04, 1.2691e-04, -4.2941e-05, 3.9397e-06),
    8: (-89.982, -6.4756e-02, 2.1036e-02, -5.2259e-03, 8.0427e-04, -6.3336e-05, 0.0),
    9: (-4.6463, -4.7512e-02, 1.4006e-02, -3.1171e-03, 3.7194e-04, -1.9439e-05, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8}  # number: front surface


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
out["bf"] = first_order(lens).bfl
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
