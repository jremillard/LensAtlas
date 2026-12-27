"""US11092785B2/embodiment-9: miniature camera lens, 5 elements, 3.77 mm, f/2.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 350.0
STOP = 1
EPD = 3.77 / 2.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.344, None),  # 1: stop
    (1.293, 0.535, (1.545, 56.1)),
    (4.923, 0.111, None),
    (13.584, 0.18, (1.686, 18.4)),
    (4.02, 0.171, None),  # 5
    (0.0, 0.143, None),
    (186.22, 0.312, (1.614, 26)),
    (-28.921, 0.509, None),
    (5.723, 0.336, (1.614, 26)),
    (5.077, 0.31, None),  # 10
    (2.423, 0.808, (1.534, 55.9)),
    (1.549, 0.4, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.378, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.16285, -2.8725e-02, 1.3024e-01, -6.398e-01, 1.5743e+00, -2.3324e+00, 1.8246e+00, -6.3497e-01, 0.0, 0.0),
    3: (17.473, -1.2762e-01, 7.3749e-02, -1.2671e-02, 7.2644e-02, -4.288e-01, 4.9417e-01, -2.2101e-01, 0.0, 0.0),
    4: (90.679, -1.6512e-01, 5.4311e-01, -5.7836e-01, 8.9022e-01, -1.5631e+00, 1.7184e+00, -7.5484e-01, 0.0, 0.0),
    5: (-16.49, -3.0215e-02, 2.7336e-01, 1.2999e+00, -5.9629e+00, 1.2728e+01, -1.3506e+01, 6.1032e+00, 0.0, 0.0),
    7: (99.0, -2.4172e-01, -1.7823e-02, 4.2694e-01, -2.1405e+00, 5.2062e+00, -6.4841e+00, 3.4595e+00, 0.0, 0.0),
    8: (-99.0, -2.2498e-01, 2.1815e-01, -1.4974e+00, 6.2393e+00, -1.6294e+01, 2.6879e+01, -2.7012e+01, 1.5101e+01, -3.5697e+00),
    9: (-29.133, -1.1761e-01, 3.1278e-01, -9.7602e-01, 1.5543e+00, -1.6873e+00, 1.2118e+00, -5.6199e-01, 1.5704e-01, -1.9948e-02),
    10: (-99.0, -1.8321e-01, 4.5455e-01, -7.9211e-01, 8.1569e-01, -5.6028e-01, 2.5576e-01, -7.2683e-02, 1.1484e-02, -7.6697e-04),
    11: (-2.9808, -4.0794e-01, 3.348e-01, -2.0536e-01, 9.2379e-02, -2.792e-02, 5.4467e-03, -6.5766e-04, 4.4763e-05, -1.3153e-06),
    12: (-1.0972, -2.6857e-01, 1.5734e-01, -7.1926e-02, 2.1422e-02, -3.7993e-03, 3.3483e-04, -3.178e-06, -1.5783e-06, 7.9179e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 7, 4: 9, 5: 11}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
