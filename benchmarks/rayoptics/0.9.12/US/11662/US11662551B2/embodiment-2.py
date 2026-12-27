"""US11662551B2/embodiment-2: miniature camera lens, 4 elements, 2.68 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.68 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.261, None),  # 1: stop
    (0.837, 0.473, (1.544, 55.9)),
    (3.043, 0.118, None),
    (4.749, 0.169, (1.669, 19.4)),
    (2.093, 0.139, None),  # 5
    (0.0, 0.171, None),
    (-3.7, 0.364, (1.669, 19.4)),
    (-4.099, 0.306, None),
    (1.152, 0.334, (1.583, 30.2)),
    (0.785, 0.3, None),  # 10
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.314, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.92979, 1.7316e-01, 4.9374e-01, -2.5737e+00, 1.2988e+01, -2.95e+01, 2.8477e+01, 0.0, 0.0),
    3: (10.532, -2.1693e-01, -2.8913e-01, 2.728e+00, 6.8648e-01, -3.2227e+01, 6.2084e+01, 0.0, 0.0),
    4: (-89.8, -5.5886e-01, 1.8792e+00, -6.3439e+00, 3.6009e+01, -1.1161e+02, 1.3045e+02, 0.0, 0.0),
    5: (-6.9512, -4.527e-01, 6.5559e+00, -5.8914e+01, 3.5566e+02, -1.0614e+03, 1.2752e+03, 0.0, 0.0),
    7: (-90.0, -8.3589e-01, 2.9958e+00, -1.7977e+01, 8.1767e+01, -2.5224e+02, 4.7725e+02, -5.1216e+02, 0.0),
    8: (-8.8966, -1.1203e+00, 5.4685e+00, -2.0177e+01, 5.4077e+01, -8.6204e+01, 7.1262e+01, -2.37e+01, 0.0),
    9: (-13.278, -1.6362e+00, 3.1311e+00, -3.9884e+00, 4.5499e+00, -4.0424e+00, 2.2666e+00, -6.873e-01, 8.5756e-02),
    10: (-7.7916, -9.4414e-01, 1.832e+00, -3.0269e+00, 3.8621e+00, -3.4606e+00, 1.9848e+00, -6.4284e-01, 8.8576e-02),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9}  # number: front surface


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
