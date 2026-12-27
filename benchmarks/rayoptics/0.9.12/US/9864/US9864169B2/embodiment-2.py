"""US9864169B2/embodiment-2: miniature camera lens, 4 elements, 3.204 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.204 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (96.55132457, 0.4, (1.62, 60.32)),  # 1
    (3.786170395, 10.159, None),
    (5.514297637, 1.137, (1.514, 56.55)),
    (-5.622467525, 0.025, None),
    (0.0, 2.401, None),  # 5: stop
    (-6.238929767, 0.703, (1.642, 22.46)),
    (4.17933723, 0.288, None),
    (4.480063294, 2.5, (1.544, 56.09)),
    (-3.839895263, 2.636, None),
    (0.0, 0.7, (1.517, 64.13)),  # 10
    (0.0, 2.051, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.692948, 1.642107e-03, 1.994389e-05, 4.697419e-06, -1.269167e-06),
    4: (-11.68885, -4.817611e-03, 9.298944e-04, -1.14354e-04, 6.167608e-06),
    6: (-6.409486, -1.907146e-02, 1.367434e-03, -1.146448e-04, 1.953134e-06),
    7: (-0.7467641, -2.173473e-02, 1.803852e-03, -1.851475e-04, 7.040105e-06),
    8: (-1.354939, -4.942691e-03, 2.354642e-06, 3.905214e-05, -4.822073e-06),
    9: (-0.5848463, 2.636232e-03, 2.577946e-04, 2.710188e-05, -3.457567e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8}  # number: front surface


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
