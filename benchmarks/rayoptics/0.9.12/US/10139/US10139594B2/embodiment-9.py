"""US10139594B2/embodiment-9: miniature camera lens, 4 elements, 8.79 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.79 / 2.88

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.475, None),  # 1: stop
    (2.462, 0.937, (1.515, 56.5)),
    (20.303, 0.302, None),
    (-11.608, 2.246, (1.66, 20.4)),
    (-25.574, 1.111, None),  # 5
    (-32.258, 1.304, (1.66, 20.4)),
    (8.46, 0.409, None),
    (-2.256, 0.489, (1.544, 55.9)),
    (-2.395, 1.337, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 0.82, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.081992, -4.6898e-03, 8.8565e-03, -1.7589e-02, 1.6552e-02, -8.6189e-03, 2.291e-03, -2.4311e-04),
    3: (90.0, -2.2914e-03, -3.4173e-03, 2.6826e-03, -1.4665e-03, 4.0627e-04, 4.1706e-06, 0.0),
    4: (25.578, 2.8569e-03, 3.2104e-05, 1.1436e-03, -2.9878e-04, 1.3339e-04, 1.0371e-05, 0.0),
    5: (-87.543, 3.8912e-05, 3.4027e-03, 1.2358e-03, -8.6424e-04, 4.4316e-04, 0.0, 0.0),
    6: (-25.339, -5.4143e-02, 5.8134e-03, -6.4431e-03, 2.8719e-03, -6.8638e-04, 1.5741e-04, 0.0),
    7: (15.301, -6.0369e-02, 1.7812e-02, -6.0686e-03, 1.1862e-03, -1.0221e-04, 5.1608e-06, 0.0),
    8: (-1.0934, -7.3738e-03, 4.1809e-02, -1.0889e-02, -1.6114e-03, 1.2653e-03, -2.1452e-04, 1.2082e-05),
    9: (-1.3279, 7.9063e-03, 1.8529e-02, -2.2054e-03, -1.3204e-03, 4.052e-04, -3.8548e-05, 1.0908e-06),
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
