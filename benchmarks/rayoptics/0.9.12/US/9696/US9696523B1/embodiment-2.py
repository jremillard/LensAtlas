"""US9696523B1/embodiment-2: miniature camera lens, 5 elements, 3.669 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 3.669 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.26, None),  # 1
    (0.0, -0.26, None),  # 2: stop
    (1.53, 0.747, (1.544, 56)),
    (-30.087, 0.03, None),
    (10.228, 0.24, (1.651, 21.5)),  # 5
    (2.52, 0.364, None),
    (21.627, 0.325, (1.651, 21.5)),
    (11.013, 0.316, None),
    (-11.011, 0.783, (1.544, 56)),
    (-1.078, 0.374, None),  # 10
    (-1.809, 0.382, (1.544, 56)),
    (2.335, 0.292, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.425, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-7.4064, 2.4064e-01, -2.2328e-01, 1.6608e-01, -3.805e-02, -6.351e-02, 2.636e-02),
    4: (305.84, -1.173e-01, 5.2701e-01, -1.0625e+00, 6.92e-01, 1.0041e-01, -2.045e-01),
    5: (106.24, -1.4377e-01, 7.1457e-01, -1.3393e+00, 9.3369e-01, 4.3264e-02, -2.2371e-01),
    6: (-2.704, -2.395e-02, 3.4061e-01, -4.8589e-01, 4.7101e-01, -2.495e-01, 1.0493e-01),
    7: (317.05, -2.0952e-01, 1.2376e-01, -1.5496e-01, 1.3746e-01, 4.7264e-02, -9.223e-02),
    8: (-89.526, -1.611e-01, 8.5108e-02, -8.597e-02, 9.4458e-02, -2.491e-02, -5.08e-03),
    9: (-6.9693, -6.994e-02, 7.4813e-02, -1.8888e-01, 1.9439e-01, -7.935e-02, 1.11e-02),
    10: (-5.6263, -2.4607e-01, 3.7088e-01, -4.0599e-01, 2.438e-01, -6.908e-02, 7.304e-03),
    11: (-9.9648, -3.712e-02, -5.985e-02, 4.7889e-02, -1.316e-02, 1.626e-03, -7.71e-05),
    12: (-1.1857, -1.3574e-01, 4.8053e-02, -1.327e-02, 2.153e-03, -1.8e-04, 6.3e-06),
}  # fmt: skip

ELEMENTS = {1: 3, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
