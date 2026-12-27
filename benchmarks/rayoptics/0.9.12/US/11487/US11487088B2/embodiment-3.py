"""US11487088B2/embodiment-3: wide-angle lens, 7 elements, 5.14 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.14 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.9347, 0.38, (1.545, 56.1)),  # 1
    (4.014, 0.221, None),
    (0.0, 0.117, None),  # 3: stop
    (7.958, 0.878, (1.545, 56.1)),
    (-4.6924, -0.109, None),  # 5
    (0.0, 0.139, None),
    (6.5232, 0.275, (1.669, 19.5)),
    (3.3777, 0.633, None),
    (4.8256, 0.28, (1.669, 19.5)),
    (4.5078, 0.365, None),  # 10
    (-4.1784, 0.535, (1.582, 30.2)),
    (-120.7182, 0.074, None),
    (4.1276, 1.081, (1.544, 56)),
    (-1.6989, 0.227, None),
    (13.5886, 0.666, (1.534, 55.9)),  # 15
    (1.2479, 1.0, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.363, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (0.0633193, -1.47678934e-02, -9.88613388e-03, 8.06287279e-03, -7.86083906e-03, 3.06010305e-03, -3.42962339e-04, 0.0, 0.0, 0.0),
    2: (6.13604, -3.78139069e-02, -4.27852304e-03, -6.55802069e-03, 1.63420867e-03, 9.90616369e-04, -3.25313777e-04, 0.0, 0.0, 0.0),
    4: (11.0818, -2.30668594e-02, -3.82268752e-03, -1.58200841e-04, 3.98917418e-04, 8.41584587e-04, -1.56258057e-04, 0.0, 0.0, 0.0),
    5: (0.0, 1.19256231e-02, -4.6972415e-02, 4.67478108e-02, -3.52231394e-02, 1.87556104e-02, -5.93864383e-03, 8.10483554e-04, 0.0, 0.0),
    7: (0.0, -7.81726017e-03, 2.44661128e-03, -2.31151703e-02, 2.89067142e-02, -1.8383648e-02, 5.89423455e-03, -7.88059582e-04, 0.0, 0.0),
    8: (0.0, -3.54510485e-02, 3.62188414e-02, -4.36315867e-02, 3.19347846e-02, -1.47223863e-02, 3.76854898e-03, -4.2720347e-04, 0.0, 0.0),
    9: (-91.9259, 8.63212468e-03, -4.34496395e-02, 6.77197504e-03, 2.23164411e-02, -2.47569826e-02, 1.09703112e-02, -2.14882942e-03, 1.35759313e-04, 0.0),
    10: (0.0, -6.80604067e-02, 6.32778886e-02, -8.6986701e-02, 7.67486605e-02, -4.36149443e-02, 1.58867573e-02, -3.60661614e-03, 4.59966994e-04, -2.46654559e-05),
    11: (0.0, 1.45222179e-02, -2.7056502e-02, 4.19388531e-02, -5.21136401e-02, 4.16638096e-02, -1.91905532e-02, 4.92917117e-03, -6.57085693e-04, 3.54586288e-05),
    12: (0.0, -1.09480857e-02, -3.68637724e-02, 7.04178915e-03, 4.76645239e-03, -3.08597971e-03, 8.12604874e-04, -1.02522489e-04, 4.98594809e-06, 0.0),
    13: (0.0, 9.93486739e-03, -1.81125255e-02, 8.27135431e-03, -2.38239677e-03, 3.71640333e-04, -3.01779402e-05, 1.1723937e-06, -1.61126045e-08, 0.0),
    14: (-7.13106, -1.95241766e-02, 4.3662307e-02, -1.78891917e-02, 3.63522871e-03, -4.38715035e-04, 3.30623775e-05, -1.53772127e-06, 4.08260802e-08, -4.82962933e-10),
    15: (0.0, -6.18390877e-02, 9.02309617e-03, 6.17393493e-04, -3.3215595e-04, 4.35895966e-05, -2.8804012e-06, 9.84645187e-08, -1.38986902e-09, 0.0),
    16: (-4.47643, -3.74746463e-02, 1.04492955e-02, -2.05213313e-03, 2.73777879e-04, -2.43281091e-05, 1.40647238e-06, -5.07047947e-08, 1.03534494e-09, -9.14667554e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13, 7: 15}  # number: front surface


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
