"""US10578838B2/embodiment-4: miniature camera lens, 5 elements, 5.14 mm, f/2.69. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.14 / 2.69

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.435, None),  # 1: stop
    (1.295, 0.607, (1.545, 56)),
    (11.816, 0.136, None),
    (-5.723, 0.24, (1.66, 20.4)),
    (5.321, 0.251, None),  # 5
    (0.0, 0.11, None),
    (6.491, 0.343, (1.66, 20.4)),
    (22.196, 0.333, None),
    (-4.684, 0.31, (1.566, 37.4)),
    (-4.955, 1.096, None),  # 10
    (-2.976, 0.518, (1.544, 56)),
    (14.994, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.361, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.19022, 3.9531e-04, 7.3354e-02, -1.1992e-01, 1.0867e-01, -8.3562e-03, 0.0, 0.0),
    3: (76.822, -2.23e-02, 3.5885e-01, -1.072e+00, 1.7351e+00, -1.0132e+00, 0.0, 0.0),
    4: (2.0354, 9.1446e-02, 4.1634e-01, -1.5031e+00, 2.9466e+00, -2.6351e+00, 6.8296e-01, 0.0),
    5: (20.084, 5.2396e-02, 6.6695e-01, -2.4937e+00, 6.0551e+00, -6.8991e+00, 2.9004e+00, 0.0),
    7: (15.255, -2.3014e-01, 2.1123e-01, -3.9334e-01, 1.0753e+00, -8.3422e-01, 1.4862e-01, 0.0),
    8: (90.0, -2.5874e-01, 5.3563e-02, 2.1119e-01, -4.1111e-01, 7.2733e-01, -3.8318e-01, 0.0),
    9: (-16.436, -1.5142e-01, -3.3488e-02, -4.5703e-02, 3.3097e-01, -3.7264e-01, 2.0376e-01, -7.2624e-02),
    10: (-17.189, 3.4366e-04, 4.8047e-03, 4.5503e-02, -3.0512e-02, -1.0154e-02, 1.12e-02, -2.2002e-03),
    11: (-19.759, -1.9117e-01, 1.7372e-01, -9.9325e-02, 3.6074e-02, -7.7153e-03, 8.8412e-04, -4.185e-05),
    12: (25.672, -1.3683e-01, 8.7379e-02, -4.1123e-02, 1.2336e-02, -2.3345e-03, 2.5005e-04, -1.1151e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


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
