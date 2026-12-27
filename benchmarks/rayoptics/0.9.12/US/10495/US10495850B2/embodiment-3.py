"""US10495850B2/embodiment-3: miniature camera lens, 6 elements, 4.58 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.58 / 2.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.27, 0.6, (1.834, 37.2)),  # 1
    (2.614, 1.15, None),
    (5.273, 2.59, (1.806, 40.9)),
    (-11.157, 0.059, None),
    (0.0, 0.176, None),  # 5: stop
    (-200.0, 0.442, (1.639, 23.5)),
    (3.339, 0.201, None),
    (4.521, 1.414, (1.544, 56)),
    (-2.48, 0.571, None),
    (4.503, 0.445, (1.584, 28.2)),  # 10
    (3.498, 1.026, None),
    (2.934, 0.569, (1.584, 28.2)),
    (1.583, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.621, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    6: (-0.0039071, -6.2363e-02, 3.7339e-02, -1.9988e-02, -2.7777e-04, 0.0, 0.0, 0.0),
    7: (-2.6283, -8.036e-02, 5.0712e-02, -3.001e-02, 1.4543e-02, -3.9974e-03, 0.0, 0.0),
    8: (-37.997, 1.5153e-02, -2.5386e-02, 9.5002e-03, 6.2996e-04, -5.426e-04, 0.0, 0.0),
    9: (-0.44433, 6.5615e-03, -2.3283e-02, 1.7807e-02, -9.4058e-03, 2.4165e-03, -1.9378e-04, 0.0),
    10: (-19.438, 3.4341e-02, -2.4204e-02, 6.8354e-03, -2.763e-03, 6.4894e-04, -5.4705e-05, 0.0),
    11: (-0.85728, 5.7851e-04, 8.9602e-03, -1.1253e-02, 4.1675e-03, -7.4277e-04, 6.6088e-05, -2.3654e-06),
    12: (-21.181, -7.0368e-02, 1.2061e-02, -4.0426e-04, -4.7081e-05, 2.2425e-06, 7.0375e-08, 0.0),
    13: (-6.141, -4.1768e-02, 9.7815e-03, -1.8704e-03, 2.452e-04, -2.1263e-05, 1.1054e-06, -2.5432e-08),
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
