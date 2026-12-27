"""US10302916B2/embodiment-9: miniature camera lens, 4 elements, 3.26 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.26 / 1.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.132, None),  # 1: stop
    (3.065, 0.929, (1.548, 40.4)),
    (-6.693, 0.085, None),
    (0.0, 0.494, None),
    (-3.262, 0.29, (1.615, 23.8)),  # 5
    (-4.0, 0.405, None),
    (-0.941, 0.453, (1.647, 19.5)),
    (-1.222, -0.435, None),
    (0.0, 0.535, None),
    (1.407, 0.912, (1.647, 19.5)),  # 10
    (1.711, 1.0, None),
    (0.0, 0.3, (1.51, 64.2)),
    (0.0, 0.198, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-13.018, 4.3644e-02, -3.2612e-02, -1.5547e-02, 2.134e-02, -8.3554e-03, 1.4504e-09, 0.0),
    3: (4.2729, -1.7612e-02, -4.0588e-02, 2.6764e-02, -1.0547e-02, 1.1629e-03, 3.0507e-10, 0.0),
    5: (-4.1958, 7.7581e-02, -2.8055e-01, 3.7566e-01, -3.1834e-01, 1.3723e-01, -2.2849e-02, 0.0),
    6: (-18.002, 1.5602e-01, -1.9696e-01, 9.7083e-02, 4.9543e-02, -1.1049e-01, 5.6059e-02, -9.2753e-03),
    7: (-1.0708, 5.3748e-01, -7.1871e-01, 6.3762e-01, -3.1894e-01, 8.7598e-02, -1.0783e-02, 1.644e-04),
    8: (-0.49083, 1.8909e-01, -3.3642e-01, 5.4769e-01, -5.5738e-01, 3.3596e-01, -1.0072e-01, 1.1588e-02),
    10: (-1.7259, -1.4341e-01, 8.305e-02, -3.4002e-02, 7.2786e-03, -1.4967e-04, -2.0217e-04, 2.29e-05),
    11: (-1.4714, -1.1378e-01, 5.3162e-02, -2.2957e-02, 6.3752e-03, -9.6665e-04, 6.6205e-05, -1.3484e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 10}  # number: front surface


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
