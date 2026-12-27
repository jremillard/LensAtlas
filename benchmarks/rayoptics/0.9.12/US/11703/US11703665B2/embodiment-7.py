"""US11703665B2/embodiment-7: wide-angle lens, 6 elements, 3.35 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.35 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.6388, 0.344, (1.545, 56.1)),  # 1
    (6.6156, 0.08, None),
    (0.0, 0.279, None),  # 3: stop
    (-6.6994, 0.432, (1.544, 56)),
    (-2.0241, -0.248, None),  # 5
    (0.0, 0.323, None),
    (-5.9176, 0.305, (1.679, 18.4)),
    (-200.0, 0.626, None),
    (-1.7577, 1.015, (1.562, 44.6)),
    (-0.9319, 0.03, None),  # 10
    (3.4019, 0.535, (1.679, 18.4)),
    (-8.5845, 0.066, None),
    (-3.3169, 0.35, (1.679, 18.4)),
    (1.3865, 0.8, None),
    (0.0, 0.11, (1.517, 64.2)),  # 15
    (0.0, 0.493, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (3.01359, -3.464894e-02, -1.1481183e-02, -2.6168672e-02, -5.3841333e-03, 1.4740881e-03, 0.0, 0.0, 0.0, 0.0),
    2: (17.0707, -2.9595306e-02, -2.934707e-02, -1.6162547e-02, -7.5390345e-03, 1.6699917e-02, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -5.4484726e-02, -5.9213583e-02, -6.3735092e-02, -1.2861137e-01, 4.7286337e-01, -7.1411675e-01, 0.0, 0.0, 0.0),
    5: (0.767015, -1.2112123e-01, -2.311186e-02, 1.7437129e-01, -7.8360218e-01, 1.1072952e+00, -6.6022279e-01, 0.0, 0.0, 0.0),
    7: (0.0, -2.0055562e-01, -8.7256199e-02, 5.9645491e-01, -1.9715622e+00, 3.2206087e+00, -2.709352e+00, 9.2786442e-01, 0.0, 0.0),
    8: (-0.0000000000230642, -8.7913568e-02, -7.8831898e-02, 2.8428606e-01, -5.7305367e-01, 6.812675e-01, -4.7532294e-01, 1.798198e-01, -2.8028264e-02, 0.0),
    9: (-1.86797, 7.9523926e-03, -8.9180033e-02, 9.2517363e-02, -5.9266e-02, 3.658405e-03, 1.9809056e-02, -9.2224466e-03, 1.1981536e-03, 0.0),
    10: (-1.50771, 1.6632237e-02, 9.8962669e-02, -3.2536429e-01, 3.6973098e-01, -2.2819767e-01, 7.9360538e-02, -1.4333825e-02, 1.0392124e-03, 0.0),
    11: (-88.0431, 6.260757e-02, -8.0238603e-02, 7.067413e-02, -4.109919e-02, 1.4135375e-02, -2.8497644e-03, 3.264635e-04, -1.9315674e-05, 4.4620163e-07),
    12: (-8.62758, -8.1481451e-02, 1.5843744e-01, -1.0225523e-01, 3.5585165e-02, -7.4735999e-03, 9.7291841e-04, -7.6879671e-05, 3.3813907e-06, -6.3538782e-08),
    13: (-89.1691, 1.1584206e-02, 8.6100391e-04, -5.2986873e-04, 7.974061e-05, -7.0224931e-06, 4.3116668e-07, -1.8590146e-08, 4.9264281e-10, -5.8320228e-12),
    14: (-1.22011, -1.3359074e-01, 4.5728598e-02, -1.0514459e-02, 1.5762366e-03, -1.5110675e-04, 9.1214925e-06, -3.3366069e-07, 6.7185404e-09, -5.6792971e-11),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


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
