"""US9063320B2/embodiment-5: miniature camera lens, 6 elements, 7.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 7.5 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.346, 1.396, (1.544, 56.11)),  # 1
    (-181.735, 0.161, None),  # 2: stop
    (7.383, 0.58, (1.651, 21.54)),
    (3.267, 0.793, None),
    (131.746, 0.568, (1.544, 56.11)),  # 5
    (-20.926, 0.04, None),
    (9.63, 0.548, (1.544, 56.11)),
    (8.955, 0.624, None),
    (-13.88, 1.587, (1.531, 55.75)),
    (-1.715, 0.232, None),  # 10
    (-9.603, 0.9, (1.544, 56.11)),
    (2.076, 0.538, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),  # 15
    (0.0, 0.522, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.9045e-04, 9.0958e-05, 3.5561e-05, 2.8531e-06, 0.0, 0.0),
    2: (0.0, -4.0164e-03, 4.3586e-03, -1.043e-03, 7.9637e-05, 0.0, 0.0),
    3: (0.0, -2.331e-02, 9.3867e-03, -2.2916e-03, 1.9297e-04, 0.0, 0.0),
    4: (0.0, -2.3099e-02, 7.2908e-03, -1.7619e-03, 1.7731e-04, 0.0, 0.0),
    5: (0.0, -3.9754e-03, -1.0856e-03, 1.2058e-04, -1.1398e-04, 0.0, 0.0),
    6: (0.0, -1.8281e-03, -4.3708e-04, -4.0507e-05, -6.6603e-05, 0.0, 0.0),
    7: (0.0, -1.2824e-02, 2.6316e-04, 1.9175e-04, -3.2604e-05, 0.0, 0.0),
    8: (0.0, -1.3016e-02, -4.0466e-04, -1.0013e-05, -8.3743e-07, 0.0, 0.0),
    9: (0.0, -2.4335e-03, 7.575e-05, -6.4068e-04, 1.0844e-04, -1.2481e-05, 0.0),
    10: (-4.5244, -1.269e-02, 2.3371e-03, -3.8086e-04, 3.2152e-05, -6.7759e-07, 0.0),
    11: (-156.57, -1.5362e-02, 9.3412e-04, 3.4638e-05, -3.3661e-06, 5.7801e-08, 0.0),
    12: (-7.8307, -1.0542e-02, 1.1403e-03, -1.0904e-04, 6.2237e-06, -2.0649e-07, 3.3869e-09),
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
