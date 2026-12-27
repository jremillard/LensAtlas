"""US8693108B2/embodiment-6: miniature camera lens, 5 elements, 3.08 mm, f/2.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.08 / 2.18

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.418, 0.531, (1.53, 55.8)),
    (-73.673, 0.277, None),
    (-0.948, 0.23, (1.632, 23.4)),
    (-1.659, 0.063, None),  # 5
    (1.911, 0.3, (1.53, 55.8)),
    (11.676, 0.417, None),
    (-1.024, 0.473, (1.544, 55.9)),
    (-0.733, 0.259, None),
    (8.821, 0.346, (1.53, 55.8)),  # 10
    (1.053, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.4191, 1.6351e-02, 1.5369e-01, -1.2196e+00, 3.0161e+00, -4.1809e+00, 1.5688e+00),
    3: (-1.0, -1.233e-01, -3.1264e-01, 4.3118e-01, -1.5284e+00, 2.1755e+00, -1.187e+00),
    4: (-4.6306, 7.1527e-02, 9.9503e-03, -6.4828e-01, 7.7072e-01, 8.295e-01, -9.1025e-01),
    5: (-12.959, 6.7473e-02, 5.3419e-01, -9.2329e-01, -9.6467e-02, 1.7698e+00, -1.2478e+00),
    6: (-10.395, -1.762e-01, 3.8818e-01, -1.6547e+00, 4.3197e+00, -7.1276e+00, 4.116e+00),
    7: (9.4365, -1.2074e-01, -3.4773e-01, 1.2395e+00, -1.8817e+00, 9.3734e-01, 4.7318e-02),
    8: (-1.2264, 8.4549e-03, -3.9659e-01, 5.06e-01, 9.49e-01, -1.4865e+00, 5.2213e-01),
    9: (-3.3115, -3.5695e-01, 5.4106e-01, -9.6097e-01, 1.398e+00, -9.0168e-01, 2.0265e-01),
    10: (20.068, -1.6325e-01, -9.2973e-04, 9.0174e-02, -8.9432e-02, 3.4995e-02, -4.6687e-03),
    11: (-6.8619, -1.6322e-01, 1.2689e-01, -8.3313e-02, 3.2297e-02, -7.127e-03, 6.8734e-04),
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
