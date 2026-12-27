"""US10509202B2/embodiment-3: wide-angle lens, 6 elements, 1.63 mm, f/1.27. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.63 / 1.27

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.781, 0.75, (1.79, 46.5)),  # 1
    (3.077, 0.753, None),
    (6.403, 0.365, (1.536, 55.9)),
    (1.613, 0.804, None),
    (2.629, 0.424, (1.637, 20.4)),  # 5
    (9.917, 0.9, None),
    (-1.53, 0.58, (1.637, 20.4)),
    (-2.243, 0.004, None),
    (0.0, 0.046, None),  # 9: stop
    (2.775, 1.598, (1.619, 23.3)),  # 10
    (-3.018, 1.517, None),
    (4.827, 1.592, (1.619, 23.3)),
    (8.62, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.308, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-90.0, -7.7547e-03, 1.0848e-02, -2.4779e-03, 2.5913e-04, 8.0366e-06, -2.3076e-06, 0.0),
    4: (-1.3836, -7.2248e-02, 4.7393e-02, -2.1791e-02, 7.564e-03, -1.4667e-03, 1.0757e-04, 0.0),
    5: (-5.3579, 1.0883e-03, -1.6036e-02, -2.1441e-02, 1.8449e-02, -4.6558e-03, 3.9025e-04, 0.0),
    6: (-90.0, 2.4047e-02, -3.0331e-02, 3.0567e-03, 4.9548e-03, -9.0221e-04, 0.0, 0.0),
    7: (-0.22123, 1.2449e-01, -9.6481e-02, 7.4049e-02, -3.593e-02, 1.0905e-02, -1.2876e-03, 0.0),
    8: (-2.8163, -8.3454e-03, -1.6167e-02, 1.5427e-02, -5.6225e-03, 7.3441e-04, 1.8583e-04, 0.0),
    10: (-3.6001, -4.2019e-02, 2.3349e-02, -1.0547e-02, 3.1489e-03, -4.8879e-04, 3.9151e-05, 0.0),
    11: (-0.90306, -1.5899e-02, 6.6461e-03, -5.9921e-03, 3.2241e-03, -9.0053e-04, 1.0713e-04, 0.0),
    12: (-1.1393, -3.02e-02, -1.8788e-03, -3.3176e-03, 2.878e-03, -1.5009e-03, 3.9619e-04, -3.8631e-05),
    13: (5.8206, -1.2138e-02, -1.302e-02, -5.3708e-04, 1.4522e-03, -2.7073e-04, 9.4502e-06, 8.8666e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 10, 6: 12}  # number: front surface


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
