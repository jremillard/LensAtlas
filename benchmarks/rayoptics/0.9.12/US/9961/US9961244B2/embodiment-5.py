"""US9961244B2/embodiment-5: camera lens, 7 elements, 7.79 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 7.79 / 1.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.8, (1.709, 38.7)),  # 1
    (7.956, 2.107, None),
    (15.311, 2.067, (1.804, 46.6)),
    (-36.177, 0.88, None),
    (0.0, -0.78, None),  # 5: stop
    (6.059, 2.35, (1.785, 48.3)),
    (-101.67, 1.245, None),
    (-13.5, 0.8, (1.761, 26.8)),
    (5.008, 1.148, None),
    (5.707, 3.408, (1.729, 54.7)),  # 10
    (-8.095, 0.1, None),
    (-15.705, 0.8, (1.639, 23.5)),
    (20.122, 0.675, None),
    (3.524, 0.8, (1.639, 23.5)),
    (3.397, 1.0, None),  # 15
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.847, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (22.516, 2.5315e-03, -6.6091e-04, 6.7945e-05, -3.3848e-06, -1.442e-07, 1.8645e-08),
    13: (36.872, -2.3104e-03, 4.937e-04, -1.0403e-04, 1.1268e-05, -7.3728e-07, 6.9715e-20),
    14: (-3.8895, -1.1743e-02, -1.8341e-04, 1.0484e-05, -8.8605e-07, 4.0054e-15, 4.6237e-17),
    15: (-0.046134, -2.2728e-02, 4.5498e-04, -2.2112e-05, 4.2558e-07, -1.7198e-17, -1.7669e-20),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
