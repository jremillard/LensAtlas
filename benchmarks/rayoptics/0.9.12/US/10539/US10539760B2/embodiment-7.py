"""US10539760B2/embodiment-7: wide-angle lens, 6 elements, 3.63 mm, f/1.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.63 / 1.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (21.088, 1.219, (1.804, 46.5)),  # 1
    (4.463, 3.489, None),
    (-6.244, 1.515, (1.671, 19.3)),
    (35.545, 0.316, None),
    (9.876, 5.007, (2.001, 25.5)),  # 5
    (-9.776, 1.366, None),
    (0.0, 0.186, None),  # 7: stop
    (11.402, 2.159, (1.534, 55.9)),
    (-3.665, 0.134, None),
    (63.697, 1.074, (1.671, 19.3)),  # 10
    (2.792, 0.354, None),
    (8.724, 2.27, (1.534, 55.9)),
    (-7.533, 2.964, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.294, None),  # 15
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.371, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.9825, 1.0212e-03, -1.1967e-04, 3.553e-06, -6.4692e-09, -7.4412e-23, -3.8806e-25),
    4: (99.0, 5.7961e-03, -2.3127e-04, 1.198e-05, -3.6577e-07, -7.5383e-23, -3.8805e-25),
    8: (5.012, 1.2385e-03, 2.999e-05, 7.5525e-06, -1.3551e-06, -3.4622e-23, 0.0),
    9: (-8.7101, -2.1677e-03, 2.3223e-04, -9.6774e-06, -1.0649e-06, -3.46e-23, 0.0),
    10: (-99.0, -9.9992e-03, 5.4213e-04, -2.4683e-05, 1.8823e-07, -3.463e-23, 0.0),
    11: (-5.0888, -1.1426e-03, 1.0695e-04, -1.6594e-05, 9.3673e-07, -3.4632e-23, 0.0),
    12: (-9.1801, 6.4625e-03, -6.1382e-04, 3.4669e-05, -9.9471e-07, -8.0863e-22, -3.8805e-25),
    13: (-7.2755, 4.9408e-04, -3.9007e-05, 3.4697e-05, -1.7322e-06, -8.0609e-22, -3.8805e-25),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
