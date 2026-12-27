"""US10175454B2/embodiment-2: wide-angle lens, 6 elements, 2.52 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.52 / 2.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-194.88, 2.034, (1.545, 56.1)),  # 1
    (4.535, 4.487, None),
    (95.607, 8.476, (1.584, 28.2)),
    (-14.1, 0.783, None),
    (5.536, 1.918, (1.544, 56)),  # 5
    (-4.97, 0.103, None),
    (0.0, 0.02, None),  # 7: stop
    (5.323, 0.518, (1.669, 19.5)),
    (2.024, 0.168, None),
    (4.457, 1.152, (1.515, 56.5)),  # 10
    (-3.918, 2.169, None),
    (-5.307, 0.5, (1.559, 40.4)),
    (7.288, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.281, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (18.064, 2.0784e-04, -7.5806e-07, -1.0914e-09, 1.7267e-11, 0.0, 0.0, 0.0),
    2: (-0.41276, -7.1941e-04, 4.9096e-05, -1.6885e-06, 6.8456e-08, 0.0, 0.0, 0.0),
    3: (96.042, -1.994e-03, 3.6526e-05, -1.757e-06, 5.8412e-08, -4.2527e-10, 0.0, 0.0),
    4: (-3.8877, -2.1748e-03, 5.1077e-04, -6.0015e-05, 2.5902e-06, 7.0353e-09, 0.0, 0.0),
    5: (-19.417, 1.0044e-02, -3.5063e-03, 7.9047e-04, -1.8205e-04, 0.0, 0.0, 0.0),
    6: (-19.864, 9.0805e-03, -1.1585e-02, -2.2294e-03, 2.2422e-03, -3.3813e-04, -7.8272e-06, 0.0),
    8: (13.044, -4.9119e-02, 1.8217e-02, -3.9926e-02, 2.0728e-02, -4.395e-03, 0.0, 0.0),
    9: (-2.8383, -6.2562e-02, 6.6494e-02, -6.3068e-02, 2.5444e-02, -3.3988e-03, -1.5553e-04, 0.0),
    10: (2.9652, -1.9916e-02, 2.6946e-02, 5.2778e-03, -2.8732e-02, 2.1958e-02, -6.8355e-03, 7.6596e-04),
    11: (-10.587, -1.4898e-02, 9.7278e-03, -4.4032e-04, 2.799e-03, -2.3766e-03, 1.241e-03, -2.1975e-04),
    12: (3.2887, -4.7163e-02, 2.5386e-02, -1.0651e-02, 3.19e-03, -6.0364e-04, 6.2912e-05, -2.6045e-06),
    13: (-10.824, -3.8404e-02, 1.4447e-02, -4.3961e-03, 8.6908e-04, -1.0736e-04, 7.2823e-06, -2.0836e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
