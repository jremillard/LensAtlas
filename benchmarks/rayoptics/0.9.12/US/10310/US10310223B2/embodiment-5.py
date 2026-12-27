"""US10310223B2/embodiment-5: miniature camera lens, 6 elements, 8.61 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.61 / 2.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.65, None),  # 1: stop
    (3.614, 1.45, (1.544, 55.9)),
    (24.67, 0.55, None),
    (28.397, 0.556, (1.544, 55.9)),
    (-6.761, 0.16, None),  # 5
    (5.469, 0.686, (1.66, 20.4)),
    (1.878, 1.54, None),
    (2934.681, 1.45, (1.639, 23.3)),
    (-11.913, 0.08, None),
    (7.566, 1.1, (1.544, 55.9)),  # 10
    (5.99, 0.149, None),
    (2.819, 0.645, (1.515, 56.5)),
    (2.546, 0.7, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.773, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.089909, -6.6574e-04, 2.7861e-04, -5.2968e-05, -1.0459e-06, 1.4349e-06, 0.0, 0.0),
    3: (-90.0, -6.6146e-03, 4.0674e-03, -1.5168e-03, 3.2874e-04, -2.513e-05, 0.0, 0.0),
    4: (83.345, -1.2073e-02, 1.5078e-02, -8.3139e-03, 2.5784e-03, -3.5902e-04, 1.9496e-05, 0.0),
    5: (-21.332, 2.0724e-02, -7.7281e-03, 2.2333e-03, -9.8359e-04, 3.9053e-04, -4.9258e-05, 0.0),
    6: (-32.835, 1.6149e-02, -2.2924e-02, 9.8462e-03, -3.2476e-03, 7.5414e-04, -8.0613e-05, 0.0),
    7: (-1.4393, -3.1652e-02, 6.6435e-03, -2.3191e-03, 6.7438e-04, -8.2834e-05, 0.0, 0.0),
    8: (-90.0, 6.4163e-03, 1.6797e-03, -5.2033e-04, 3.2549e-05, -1.5183e-06, 0.0, 0.0),
    9: (6.2064, -3.9081e-02, 3.4729e-02, -1.6216e-02, 4.6003e-03, -7.91e-04, 7.3489e-05, -2.8128e-06),
    10: (8.3938, -4.6801e-02, 2.6586e-02, -1.1113e-02, 2.2242e-03, -2.4974e-04, 1.1779e-05, 3.0136e-09),
    11: (-2.5313, -3.2352e-02, 1.4353e-02, -2.2973e-03, -2.8342e-04, 1.3817e-04, -1.7029e-05, 7.2337e-07),
    12: (-5.0185, -8.9009e-02, 3.2895e-02, -7.0218e-03, 9.3381e-04, -7.175e-05, 2.9357e-06, -6.2611e-08),
    13: (-6.3038, -5.3854e-02, 1.4282e-02, -3.1678e-03, 4.2863e-04, -3.0498e-05, 1.9385e-06, -1.0842e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
