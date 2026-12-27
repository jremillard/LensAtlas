"""US10914918B2/embodiment-2: miniature camera lens, 6 elements, 4.282 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.282 / 1.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.296, None),  # 1: stop
    (1.859, 0.486, (1.55, 38)),
    (2.964, 0.11, None),
    (6.012, 0.406, (2.1, 55.9)),
    (41.603, 0.054, None),  # 5
    (6.683, 0.248, (1.674, 23.5)),
    (2.874, 0.269, None),
    (10.382, 0.503, (1.5, 55.8)),
    (-15.593, 0.529, None),
    (-3.764, 0.43, (2.099, 21.4)),  # 10
    (-6.315, 0.274, None),
    (1.061, 0.657, (1.533, 55.7)),
    (0.97, 0.58, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.577, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58445, -3.1430824e-02, 2.9289728e-02, -2.1545206e-02, 9.63125e-03, -9.101601e-03, 5.319511e-03, -1.472521e-03),
    3: (1.4917, -4.189174e-02, -6.2530898e-02, 4.7474039e-02, 6.15239e-03, -1.7851176e-02, 1.044648e-03, 9.01463e-04),
    4: (-2.4273, 1.2594238e-02, -4.3473393e-02, -7.052838e-03, 4.0231003e-02, -2.2154717e-02, 1.319652e-03, 3.54262e-04),
    5: (1002.8, -2.607727e-03, 1.6293408e-02, -1.2218844e-01, 7.3829373e-02, 1.2771055e-02, -1.5160224e-02, 1.184448e-03),
    6: (24.305, -9.3736526e-02, 8.893338e-03, -4.5818014e-02, -3.255635e-02, 8.8403154e-02, -3.0811836e-02, -2.09776e-04),
    7: (-14.771, -2.9322453e-02, 5.2955585e-02, -1.0788461e-01, 1.8716499e-01, -1.3776744e-01, 3.222499e-02, 2.068981e-03),
    8: (-159.0, -2.3108817e-02, -4.850966e-03, 7.1358123e-02, -5.34699e-02, 9.51049e-04, 2.4284246e-02, -1.1649505e-02),
    9: (89.408, -2.3067523e-02, -6.8596037e-02, 1.2787038e-01, -9.7405907e-02, 4.3170407e-02, -5.920173e-03, -8.06446e-04),
    10: (-9.9288, 1.1552893e-01, -2.8007253e-01, 3.9368805e-01, -4.391523e-01, 3.0464835e-01, -1.1607107e-01, 1.8142829e-02),
    11: (-57.013, -1.0223399e-01, 2.0719452e-01, -2.6240748e-01, 1.7472695e-01, -6.5166823e-02, 1.27e-02, -9.9e-04),
    12: (-5.5925, -1.0223399e-01, 2.8928943e-02, -3.538893e-03, 3.32967e-05, 4.57e-05, 2.71e-06, -9.83e-07),
    13: (-4.1699, -1.3224885e-01, 1.7154208e-02, -2.643167e-03, 1.8797e-04, 2.76e-06, -8.05e-07, -1.05e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
