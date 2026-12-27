"""US10215955B2/embodiment-8: miniature camera lens, 5 elements, 3.97 mm, f/2.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.97 / 2.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.036, 0.523, (1.545, 56.1)),  # 1
    (4.37, 0.18, None),
    (0.0, 0.158, None),  # 3: stop
    (-6.213, 0.555, (1.544, 56)),
    (-2.236, 0.082, None),  # 5
    (-3.784, 0.502, (1.65, 21.5)),
    (-24.118, 0.768, None),
    (-5.085, 1.179, (1.755, 45.6)),
    (-1.382, 0.496, None),
    (-16.578, 0.43, (1.584, 28.2)),  # 10
    (1.371, 0.8, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.254, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.048308, 9.972e-03, 1.944e-02, -3.0563e-02, 3.1645e-02, -1.547e-02, 0.0, 0.0),
    2: (2.8586, 1.3411e-02, -3.2214e-02, 5.8355e-02, -9.2523e-02, 3.7013e-02, 0.0, 0.0),
    4: (-99.0, -7.6763e-02, 8.1133e-02, -2.0987e-01, 1.7131e-01, -2.5944e-02, -9.3034e-02, 0.0),
    5: (1.5422, -5.0645e-02, -3.4943e-02, 1.4311e-01, -3.6756e-01, 3.2501e-01, -1.1395e-01, 0.0),
    6: (-1.1636, -1.6715e-01, 1.8886e-02, -3.6048e-02, -6.0721e-02, 3.436e-02, 0.0, 0.0),
    7: (-42.93, -7.9335e-02, 2.282e-02, -1.8083e-02, 8.2992e-03, -2.0737e-03, 3.3375e-04, 0.0),
    8: (-0.000000029647, -7.064e-03, 2.0737e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.4792, -3.5228e-02, 5.0241e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-7.9788, -1.8128e-02, -1.6801e-02, 9.8244e-03, -2.4593e-03, 2.8364e-04, -1.2274e-05, 0.0),
    11: (-5.3853, -3.0334e-02, 4.8831e-03, -3.6304e-04, -1.6174e-05, 3.3686e-06, -1.0832e-07, -8.1728e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
