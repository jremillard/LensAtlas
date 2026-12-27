"""US9239447B1/embodiment-1: miniature camera lens, 6 elements, 3.96 mm, f/2.15. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.96 / 2.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.302, None),  # 1: stop
    (1.549, 0.652, (1.544, 55.9)),
    (92.224, 0.05, None),
    (10.708, 0.241, (1.639, 23.5)),
    (2.615, 0.685, None),  # 5
    (3.429, 0.24, (1.639, 23.5)),
    (3.054, 0.244, None),
    (-5.954, 0.499, (1.544, 55.9)),
    (-8.317, 0.048, None),
    (4.928, 0.28, (1.544, 55.9)),  # 10
    (5.646, 0.07, None),
    (1.457, 0.769, (1.514, 56.8)),
    (1.378, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.275, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.44313, -1.2788e-02, 1.8539e-03, -1.6492e-02, -7.0661e-03, 3.5734e-02, -3.2619e-02, 6.3128e-05),
    3: (-1.0, -2.5141e-02, 5.8918e-02, 7.2414e-03, -1.65e-01, 1.2746e-01, -3.4693e-02, 2.3041e-05),
    4: (-1.0, -5.7678e-02, 1.2557e-01, -5.5608e-02, -1.3466e-01, 1.1268e-01, -9.7432e-03, -2.5159e-05),
    5: (-8.6589, 4.742e-02, 7.4536e-02, -7.6446e-02, 1.3383e-01, -1.8561e-01, 1.273e-01, 7.4997e-04),
    6: (3.0, -1.2154e-01, -3.9719e-02, 1.3118e-01, -2.3966e-01, 1.6573e-01, -4.057e-02, -5.1279e-03),
    7: (-19.961, -1.9403e-02, -1.8838e-01, 3.6968e-01, -4.4923e-01, 3.1065e-01, -1.1476e-01, 1.7666e-02),
    8: (-12.633, -6.4412e-02, -1.9272e-01, 3.7461e-01, -2.6436e-01, 9.5975e-02, -1.8028e-02, 1.3788e-03),
    9: (2.7874, -3.8931e-01, 2.8671e-01, -1.0535e-01, 3.3465e-02, -1.0912e-02, 2.4546e-03, -2.39e-04),
    10: (-4.6368, 8.7979e-02, -3.3681e-01, 3.6119e-01, -2.1145e-01, 6.5865e-02, -1.0164e-02, 6.1206e-04),
    11: (-19.334, 3.1275e-01, -5.6877e-01, 4.4528e-01, -2.0855e-01, 5.6912e-02, -8.1822e-03, 4.7624e-04),
    12: (-4.1293, -1.6025e-01, -1.0928e-02, 3.1668e-02, -1.0067e-02, 1.4906e-03, -1.1046e-04, 3.3015e-06),
    13: (-1.521, -1.8371e-01, 5.7918e-02, -1.004e-02, 1.1001e-03, -1.4887e-04, 1.8862e-05, -9.5413e-07),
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
