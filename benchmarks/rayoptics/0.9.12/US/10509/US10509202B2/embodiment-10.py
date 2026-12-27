"""US10509202B2/embodiment-10: wide-angle lens, 6 elements, 1.33 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.33 / 1.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.052, 1.109, (1.79, 46.5)),  # 1
    (2.629, 1.987, None),
    (-17.668, 0.399, (1.536, 55.9)),
    (2.088, 0.976, None),
    (2.65, 0.674, (1.637, 20.4)),  # 5
    (30.544, 1.244, None),
    (-1.496, 0.565, (1.536, 55.9)),
    (-1.955, 0.28, None),
    (0.0, -0.195, None),  # 9: stop
    (2.57, 0.836, (1.619, 23.5)),  # 10
    (-5.504, 2.171, None),
    (3.551, 0.844, (1.619, 23.3)),
    (7.388, 0.3, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.305, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (39.508, -2.139e-02, 1.7982e-02, -5.2783e-03, 8.1729e-04, -6.2403e-05, 1.2608e-06, 0.0),
    4: (-1.8763, -5.6588e-02, 2.5847e-02, -1.8987e-03, -1.7046e-03, 5.2262e-04, -4.6194e-05, 0.0),
    5: (-3.8653, -1.9313e-02, -1.1851e-02, 2.5041e-03, -5.2434e-04, 5.4108e-04, -8.5853e-05, 0.0),
    6: (-90.0, -9.3781e-03, -1.0618e-02, 3.2843e-03, 5.7297e-05, 3.9484e-05, 0.0, 0.0),
    7: (-0.52982, 1.1223e-01, -1.0056e-01, 7.196e-02, -3.6616e-02, 1.082e-02, -1.2262e-03, 0.0),
    8: (-1.7964, -1.0231e-02, -1.8066e-02, 1.3013e-02, -5.2913e-03, 1.0604e-03, -1.395e-05, 0.0),
    10: (-2.8447, -4.481e-02, 2.0607e-02, -9.5612e-03, 2.9178e-03, -6.3772e-04, 1.644e-04, 0.0),
    11: (3.8365, -1.5883e-02, 3.8481e-03, -4.3133e-03, 3.1378e-03, -1.2611e-03, 2.7091e-04, 0.0),
    12: (-5.5703, -1.7382e-02, -2.1666e-02, 8.2461e-03, -5.2766e-03, 2.8984e-03, -7.2179e-04, 6.5382e-05),
    13: (-18.173, -9.1409e-03, -3.3443e-02, -1.5656e-03, 9.6766e-03, -3.7088e-03, 5.6197e-04, -3.0328e-05),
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
