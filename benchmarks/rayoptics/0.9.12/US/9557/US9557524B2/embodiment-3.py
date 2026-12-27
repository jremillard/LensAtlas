"""US9557524B2/embodiment-3: miniature camera lens, 5 elements, 6.2 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 6.2 / 2.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.5897, 0.564, (1.569, 71.3)),  # 1
    (2.01503, 0.449, None),
    (0.0, 0.322, None),  # 3: stop
    (12.3611, 1.086, (1.544, 55.9)),
    (-3.0727, 1.237, None),  # 5
    (-2.9252, 1.089, (1.544, 55.9)),
    (-2.14058, 0.421, None),
    (-0.85737, 0.846, (1.64, 23.3)),
    (-1.91596, 0.187, None),
    (2.28604, 1.718, (1.544, 55.9)),  # 10
    (16.1031, 1.6, None),
    (0.0, 0.3, (1.516, 64.1)),
    (0.0, 1.651, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0451369, -3.67124e-03, -1.57425e-03, 8.34654e-04, -4.41915e-05, 0.0, 0.0),
    2: (1.69345, -1.9939e-02, -2.78258e-02, 2.24431e-02, -1.46176e-02, 0.0, 0.0),
    4: (1.0, -1.00541e-02, -5.98049e-03, 5.28213e-03, 2.16357e-03, -6.37017e-04, 0.0),
    5: (0.398751, -1.52415e-02, -3.73591e-03, 1.69638e-03, 9.20851e-04, -1.03587e-03, 4.46123e-04),
    6: (0.981615, -1.11877e-02, 5.18544e-04, 1.69243e-04, 2.85586e-04, 0.0, 0.0),
    7: (-0.143769, -8.46543e-03, -1.12277e-03, 3.20316e-04, 2.46112e-05, 0.0, 0.0),
    8: (-1.95542, -4.38015e-02, 1.02017e-02, -8.09905e-04, 0.0, 0.0, 0.0),
    9: (-1.05335, 1.32906e-02, -1.09613e-03, 2.07161e-04, 6.54332e-06, -4.40947e-06, 2.85987e-07),
    10: (-6.21581, -1.52115e-03, 4.08234e-04, -1.70656e-04, 1.9471e-05, -9.20358e-07, 0.0),
    11: (-69.4168, -1.17116e-03, -1.25816e-04, -4.42654e-05, 5.45171e-06, -2.49597e-07, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
