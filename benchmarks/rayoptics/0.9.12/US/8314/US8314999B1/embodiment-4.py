"""US8314999B1/embodiment-4: miniature camera lens, 4 elements, 3.61 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.61 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.085, None),  # 1: stop
    (1.56085, 0.513, (1.544, 55.9)),
    (28.4191, 0.08, None),
    (9.6712, 0.481, (1.65, 21.4)),
    (3.2148, 0.794, None),  # 5
    (3.1737, 0.478, (1.544, 55.9)),
    (1.61079, 0.197, None),
    (1.11669, 0.665, (1.544, 55.9)),
    (1.26775, 0.5, None),
    (0.0, 0.3, (1.516, 64.1)),  # 10
    (0.0, 0.189, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.9004, 1.41028e-01, -1.65254e-01, 3.08541e-02, -2.67153e-01, 3.29279e-01, 2.70187e-01, -7.74465e-01),
    3: (-1.0, -3.16333e-01, 2.18718e-01, -3.06591e-02, -1.38777e-01, 9.21151e-02, 1.70624e-01, -4.90971e-01),
    4: (-1.0, -2.52174e-01, 3.39679e-01, -5.027e-02, 1.99421e-01, -1.74248e-01, -3.2289e-01, 2.26114e-01),
    5: (1.33529, -2.56802e-02, 1.76501e-01, -5.48387e-02, 4.50207e-02, 4.44982e-02, 7.01662e-02, -1.63805e-01),
    6: (3.39999, -7.09362e-02, -4.52782e-02, 4.0448e-02, -2.92674e-02, 0.0, 0.0, 0.0),
    7: (-16.7675, -6.18803e-02, 4.49273e-02, -3.24982e-02, 8.01995e-05, 3.72155e-03, -8.11925e-04, 0.0),
    8: (-0.769257, -5.96583e-01, 5.01473e-01, -3.40382e-01, 1.24855e-01, -1.99571e-02, 7.41554e-04, 0.0),
    9: (-1.2145, -3.34871e-01, 2.32705e-01, -1.14976e-01, 3.08459e-02, -3.92909e-03, 1.72329e-04, 0.0),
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
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
