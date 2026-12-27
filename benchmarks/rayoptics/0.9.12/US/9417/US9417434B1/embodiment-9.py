"""US9417434B1/embodiment-9: miniature camera lens, 6 elements, 4.76 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.76 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.88, 0.797, (1.535, 55.7)),
    (-78.921, 0.261, None),
    (4.467, 0.257, (1.65, 21.4)),
    (1.883, 0.383, None),  # 5
    (10.363, 0.91, (1.535, 56.3)),
    (-5.015, 0.677, None),
    (-0.654, 0.33, (1.544, 55.9)),
    (-0.767, 0.07, None),
    (2.576, 0.683, (1.65, 21.4)),  # 10
    (1.34, 0.189, None),
    (-23.341, 0.48, (1.544, 55.9)),
    (-2.975, 0.3, None),
    (0.0, 0.372, (1.517, 64.2)),
    (0.0, 0.182, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.12614, -5.9892e-03, -5.5965e-03, -3.6381e-03, -4.5734e-03, 2.8097e-03, -2.5427e-03),
    3: (-1.0, -2.5474e-02, 1.1942e-03, -1.4582e-02, -5.5662e-03, 9.0434e-03, -3.6484e-03),
    4: (-44.726, -4.7831e-02, 7.0042e-02, -5.2863e-02, 2.5687e-02, -2.3412e-04, -2.2074e-03),
    5: (-7.2847, 6.7467e-03, 5.8405e-02, -1.4313e-02, -1.4727e-02, 3.9184e-02, -9.5059e-03),
    6: (-1.0, -6.5162e-02, -2.9924e-03, 4.8676e-03, 1.457e-03, -7.5007e-03, 1.3769e-02),
    7: (10.356, -4.7689e-02, -3.5293e-03, 4.2016e-03, 2.3787e-04, 8.4033e-04, 5.6982e-04),
    8: (-2.2098, 2.8435e-03, -4.3397e-02, 2.2611e-02, -6.9699e-03, 2.5062e-03, -1.1662e-03),
    9: (-2.9926, 5.7673e-02, -3.1872e-02, 1.0196e-02, -1.7188e-03, -1.2574e-04, 8.9558e-06),
    10: (-7.1941, -5.7769e-02, 1.7666e-02, -9.479e-03, 1.1639e-03, 3.6082e-04, -7.4685e-05),
    11: (-16.609, -3.554e-02, -1.9077e-03, 1.2637e-03, -3.6488e-04, 6.2574e-05, -4.1047e-06),
    12: (38.813, 1.3175e-02, 2.6087e-03, -9.3044e-04, 2.4588e-05, 1.2678e-05, -6.899e-07),
    13: (-70.43, 6.1675e-02, -1.6175e-02, 2.0429e-03, -2.2774e-05, -3.2308e-05, 3.2216e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
