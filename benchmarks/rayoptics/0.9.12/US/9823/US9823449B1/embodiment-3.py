"""US9823449B1/embodiment-3: miniature camera lens, 5 elements, 6.5 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.5 / 2.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.56, 1.08, (1.535, 56)),  # 1
    (-4.81, 0.05, None),
    (-5.5, 0.23, (1.609, 26)),
    (2.93, 0.23, None),
    (0.0, 0.85, None),  # 5: stop
    (12.98, 0.23, (1.535, 56)),
    (5.11, 1.04, None),
    (-3.32, 0.25, (1.545, 56)),
    (-35.18, 0.06, None),
    (9.2, 0.68, (1.643, 22)),  # 10
    (108.0, 0.26, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.48212, 1.6594e-02, 5.5809e-03, 2.5888e-03, -2.1584e-04, 4.8463e-04, 1.475e-04, 0.0),
    2: (7.3648, 8.979e-02, -4.2933e-02, 3.2145e-02, -1.5469e-02, 3.4699e-03, 0.0, 0.0),
    3: (-5.3209, 3.8395e-02, 1.5821e-02, -1.3972e-02, 5.0034e-03, 2.5795e-04, 0.0, 0.0),
    4: (-10.0, 4.517e-02, 4.8673e-02, 6.4521e-02, -1.2341e-01, 1.0435e-01, 7.3002e-03, 0.0),
    6: (-39.452, -1.9681e-01, 8.6147e-02, -3.2731e-02, 4.4601e-02, 2.5695e-02, -3.151e-02, 0.0),
    7: (-21.299, -1.4614e-01, 1.0288e-01, -6.8874e-02, 1.1407e-01, -6.6362e-02, 1.4714e-02, 0.0),
    8: (3.081, 4.2001e-02, -1.4166e-01, 9.6919e-02, -3.4081e-02, 8.8853e-04, 2.1188e-03, 0.0),
    9: (30.451, 5.1607e-02, -1.1152e-01, 7.1479e-02, -3.1721e-02, 7.9845e-03, -1.0383e-03, 5.2267e-05),
    10: (-30.0, -5.14e-02, 3.2509e-02, -1.6724e-02, 3.8515e-03, -2.9981e-04, 2.2826e-07, 0.0),
    11: (-20.0, -7.7041e-02, 2.357e-02, -3.9972e-03, -3.2628e-04, 3.0058e-04, -5.8486e-05, 4.6753e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10}  # number: front surface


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
