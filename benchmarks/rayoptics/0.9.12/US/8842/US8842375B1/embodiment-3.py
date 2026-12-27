"""US8842375B1/embodiment-3: miniature camera lens, 5 elements, 3.64 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.64 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.294, None),  # 1: stop
    (1.544, 0.461, (1.544, 55.9)),
    (3.415, 0.313, None),
    (2.981, 0.224, (1.64, 23.3)),
    (2.024, 0.176, None),  # 5
    (-65.613, 0.599, (1.544, 55.9)),
    (-1.666, 0.269, None),
    (-0.865, 0.303, (1.64, 23.3)),
    (-1.286, 0.16, None),
    (1.82, 0.9, (1.535, 55.7)),  # 10
    (1.522, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.535, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.3418, 1.2494e-01, -1.204e-02, 2.7056e-02, -2.9932e-02, 6.0247e-02, -3.5931e-02, 0.0),
    3: (-1.1672, -1.5032e-02, -2.1427e-02, 1.2076e-01, -2.9821e-01, 3.4496e-01, -1.9599e-01, 0.0),
    4: (-30.0, -1.0873e-01, -1.8322e-01, -3.0982e-02, 2.3477e-01, -2.8397e-01, 9.3828e-02, 0.0),
    5: (2.5262, -2.2508e-01, 9.4898e-02, -3.3874e-01, 5.4503e-01, -4.636e-01, 1.3796e-01, 0.0),
    6: (-30.0, -1.1456e-02, 2.9401e-02, 1.1647e-01, -1.3406e-01, 3.6453e-02, -1.4613e-03, 0.0),
    7: (-5.4891, -1.1306e-01, -1.529e-01, 4.224e-01, -2.2946e-01, 3.5386e-02, 6.9688e-04, 0.0),
    8: (-3.2953, 1.7798e-04, -6.4342e-01, 1.5316e+00, -1.3456e+00, 5.4878e-01, -8.8337e-02, 0.0),
    9: (-8.038, -3.7202e-01, 3.38e-01, -1.488e-01, 8.5288e-02, -3.6088e-02, 5.4638e-03, 0.0),
    10: (-5.1279, -3.741e-01, 2.6905e-01, -1.5055e-01, 5.3157e-02, -9.0968e-03, 4.8809e-04, 1.7064e-05),
    11: (-0.6339, -2.3701e-01, 1.0431e-01, -3.9981e-02, 1.0222e-02, -1.6872e-03, 1.6068e-04, -6.8821e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
