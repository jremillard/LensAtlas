"""US10520704B2/embodiment-5: miniature camera lens, 7 elements, 4.88 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.88 / 1.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.773, 1.2, (1.545, 56)),  # 1
    (2.039, 4.416, None),
    (-1.964, 0.8, (1.66, 20.4)),
    (-3.432, 0.286, None),
    (0.0, -0.216, None),  # 5: stop
    (8.703, 2.019, (1.544, 56)),
    (-11.686, 0.1, None),
    (5.823, 2.5, (1.639, 23.5)),
    (10.042, 0.1, None),
    (4.771, 4.115, (1.534, 55.9)),  # 10
    (-2.183, 0.018, (1.485, 53.2)),
    (-2.518, 1.562, (1.66, 20.4)),
    (-14.626, 2.0, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 1.104, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.38213, -2.8755e-03, -1.3345e-04, 7.9928e-06, -1.7316e-07),
    2: (-0.62959, -3.2687e-03, -4.735e-04, 1.3437e-05, -1.0728e-06),
    3: (-2.8071, -5.8301e-03, -2.0124e-06, 5.3504e-05, -8.9721e-06),
    4: (-3.5003, 2.6734e-03, -8.082e-05, 5.3812e-05, -5.5172e-06),
    6: (-46.289, -2.0118e-03, 8.7576e-04, -6.4928e-05, 2.0325e-06),
    7: (9.6458, -6.1875e-03, 8.4041e-04, -4.9195e-05, 2.4033e-06),
    8: (0.5844, -2.5897e-03, 1.7851e-04, -1.8548e-05, 3.1394e-07),
    9: (-7.9696, -3.5471e-03, 1.3412e-04, -3.0132e-05, 1.5463e-06),
    10: (-5.9038, -2.2266e-03, 2.543e-04, -3.5209e-05, 1.0918e-06),
    11: (-0.84528, -1.139e-03, 1.7401e-03, -3.3578e-04, 2.3127e-05),
    12: (-1.1322, -1.0137e-02, 5.7316e-04, -4.2709e-06, 4.5815e-06),
    13: (-82.518, -1.5728e-03, 5.7022e-04, -3.5438e-05, 2.4842e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 7: 12}  # number: front surface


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
