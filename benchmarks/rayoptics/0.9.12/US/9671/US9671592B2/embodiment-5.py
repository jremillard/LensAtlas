"""US9671592B2/embodiment-5: miniature camera lens, 5 elements, 3.656 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.656 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.052122, None),  # 1: stop
    (2.39061, 0.492271, (1.565, 58)),
    (16.54195, 0.536884, None),
    (-1.23181, 0.2, (1.65, 21.4)),
    (-1.41062, 0.05, None),  # 5
    (2.79647, 0.37882, (1.565, 58)),
    (3.26865, 0.460508, None),
    (-13.2436, 1.434117, (1.565, 58)),
    (-1.07762, 0.305261, None),
    (-8.49993, 0.390362, (1.607, 26.6)),  # 10
    (1.19641, 0.5, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.351778, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.583201, -1.39801e-02, -1.14615e-02, -3.3876e-02, 2.23099e-02, -1.97662e-02, 9.94471e-08),
    3: (-26.173912, -5.06812e-02, -1.96663e-02, -5.21056e-02, 3.6144e-02, 5.18266e-04, -8.78468e-03),
    4: (-4.811302, -3.54808e-02, 7.99036e-02, 1.10669e-02, -1.31313e-02, 1.32373e-03, -2.68848e-04),
    5: (-4.647588, 1.70111e-02, 7.80843e-02, 3.06095e-02, -3.45576e-02, 7.40105e-03, -6.71696e-04),
    6: (-28.439305, -2.1677e-02, -4.72731e-03, 9.38473e-03, -1.83976e-02, 1.13057e-02, -3.03176e-03),
    7: (-29.502437, -4.65193e-02, 1.39892e-02, -8.27555e-03, -2.74299e-03, 2.70788e-03, -7.12757e-04),
    8: (39.915628, 5.06752e-03, -1.93075e-03, -2.38368e-03, 6.23443e-04, 2.5623e-04, -5.29139e-05),
    9: (-3.851992, -2.36191e-02, -7.13313e-04, -4.65846e-05, 6.54081e-05, 4.05326e-05, 1.03003e-07),
    10: (3.562181, -8.21991e-03, -2.77996e-02, 5.88347e-03, 2.70564e-04, -1.53684e-04, -1.60746e-06),
    11: (-6.830542, -2.57611e-02, 2.0741e-03, -1.45727e-04, -1.93065e-06, 7.31541e-07, -4.23013e-08),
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
