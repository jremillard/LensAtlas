"""US10698180B2/embodiment-3: wide-angle lens, 7 elements, 0.97 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.97 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.51, 1.0, (1.904, 31.4)),  # 1
    (3.097, 1.918, None),
    (-19.007, 0.884, (1.544, 55.9)),
    (1.696, 1.466, None),
    (-24.088, 1.67, (1.582, 30.2)),  # 5
    (-4.533, 1.203, None),
    (0.0, 0.025, None),  # 7: stop
    (6.295, 3.22, (1.804, 46.6)),
    (-5.319, 0.041, None),
    (0.0, 0.107, None),  # 10
    (4.203, 1.006, (1.639, 23.5)),
    (0.616, 0.03, (1.485, 53.2)),
    (0.59, 3.166, (1.544, 55.9)),
    (-2.182, 0.2, None),
    (0.0, 0.3, (1.517, 64.2)),  # 15
    (0.0, 0.2, None),
    (0.0, 0.4, (1.517, 64.2)),
    (0.0, 0.16, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (17.963, 4.2822e-02, -8.8591e-03, 7.2321e-04, -2.1635e-05),
    4: (-0.80294, 1.0692e-01, 1.5522e-02, -1.0629e-02, -6.6888e-04),
    5: (-85.701, 1.4301e-02, -9.2035e-03, 5.0616e-03, -2.0591e-03),
    6: (5.6899, 3.3529e-03, 1.6321e-03, -2.5661e-03, 9.2501e-04),
    11: (-10.441, -1.9402e-02, 7.5481e-03, -4.4567e-03, 1.0117e-03),
    12: (-1.2074, -2.1637e-02, -4.3409e-02, 4.162e-02, -1.0811e-02),
    13: (-1.051, -9.9109e-02, -1.0289e-01, 1.0235e-01, -2.4403e-02),
    14: (-1.5327, -1.554e-03, 1.369e-02, -7.1278e-03, 1.2619e-03),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 11, 7: 13}  # number: front surface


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
