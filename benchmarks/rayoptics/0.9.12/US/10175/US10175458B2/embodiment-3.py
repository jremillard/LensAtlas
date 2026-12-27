"""US10175458B2/embodiment-3: miniature camera lens, 5 elements, 8.55 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 8.55 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.54, None),  # 1: stop
    (2.43, 1.344, (1.545, 56)),
    (-6.906, 0.162, None),
    (-2.896, 0.351, (1.639, 23.3)),
    (2.239, 0.076, None),  # 5
    (1.669, 0.668, (1.66, 20.4)),
    (5.199, 0.172, None),
    (-3.184, 0.438, (1.66, 20.4)),
    (-3.172, 0.196, None),
    (2.641, 0.404, (1.544, 56)),  # 10
    (2.283, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 3.83, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.14446, -7.9008e-03, 5.6835e-03, -5.0124e-03, 1.8402e-03, -2.9723e-04, 0.0),
    3: (-0.25604, 3.0393e-02, 5.4333e-02, -1.0759e-01, 7.5231e-02, -2.4053e-02, 2.8709e-03),
    4: (0.92061, 2.082e-01, -1.5174e-01, 3.6837e-02, 1.9919e-02, -1.3274e-02, 2.0404e-03),
    5: (-0.88366, 7.9153e-02, -9.3916e-02, 2.1895e-02, 9.0233e-03, -3.7631e-03, -8.3323e-05),
    6: (-0.38295, -1.207e-01, 4.7096e-02, -4.1864e-03, -3.4208e-02, 2.6753e-02, -5.666e-03),
    7: (11.936, -4.7603e-02, -2.9713e-02, 1.2909e-01, -1.5822e-01, 8.4398e-02, -1.5933e-02),
    8: (-0.072888, 1.6359e-01, -5.814e-02, 7.2076e-02, -1.0081e-01, 6.4385e-02, -1.4254e-02),
    9: (1.4405, 1.1773e-01, 5.2588e-02, -1.3323e-01, 1.1007e-01, -4.2973e-02, 7.2849e-03),
    10: (-17.624, -8.5657e-02, 3.9521e-02, -1.2038e-01, 1.3073e-01, -6.7454e-02, 1.3853e-02),
    11: (-19.305, -1.8888e-02, -8.5908e-02, 8.7693e-02, -4.879e-02, 1.4388e-02, -1.7609e-03),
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
