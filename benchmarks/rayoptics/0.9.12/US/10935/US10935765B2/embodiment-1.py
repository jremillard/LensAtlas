"""US10935765B2/embodiment-1: miniature camera lens, 6 elements, 4.037 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.037 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.204, None),  # 1: stop
    (2.123, 0.347, (1.7112, 38)),
    (3.944, 0.078, None),
    (4.782, 0.627, (1.5446, 55.9)),
    (16.201, 0.035, None),  # 5
    (5.241, 0.23, (1.6286, 23.5)),
    (2.69, 0.189, None),
    (11.944, 0.535, (1.6545, 55.8)),
    (-6.752, 0.458, None),
    (-3.271, 0.388, (1.7275, 21.4)),  # 10
    (-15.256, 0.135, None),
    (1.537, 1.017, (1.5121, 55.7)),
    (1.545, 0.442, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.436, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.11021, -1.3887598e-02, -2.682206e-03, -1.5469144e-02, 1.4637598e-02, -8.370981e-03, 5.474282e-03, -1.54975e-03),
    3: (8.6138, -1.1240073e-02, -4.6920316e-02, 3.4368839e-02, 4.653032e-03, -1.2456763e-02, 4.565027e-03, -1.339736e-03),
    4: (6.6257, 3.0763073e-02, -2.8780573e-02, 1.1869796e-02, 4.1552458e-02, -2.8028993e-02, -1.779252e-03, 1.384889e-03),
    5: (-423.89, -2.7632165e-02, 1.6824477e-02, -1.3625319e-01, 6.9898957e-02, 1.542758e-02, -1.3103549e-02, 7.92687e-04),
    6: (2.8175, -1.2525993e-01, -9.53076e-04, -3.7874847e-02, -3.3442834e-02, 8.685511e-02, -3.1422189e-02, 1.81263e-03),
    7: (-14.376, -9.641973e-03, 4.3797352e-02, -1.2989908e-01, 1.9645598e-01, -1.2935823e-01, 3.2657325e-02, 7.27441e-04),
    8: (-21.797, 1.728401e-03, -1.9682043e-02, 7.1438661e-02, -5.4175965e-02, -3.362129e-03, 2.3893751e-02, -8.986578e-03),
    9: (-179.62, -1.404477e-03, -7.6728211e-02, 1.2440929e-01, -9.7224797e-02, 4.2818235e-02, -6.516794e-03, -4.18237e-04),
    10: (-27.065, 1.4499593e-01, -2.9206891e-01, 3.9248167e-01, -4.3926655e-01, 3.0488212e-01, -1.1608668e-01, 1.7727563e-02),
    11: (-27.489, -9.3019618e-02, 2.0935475e-01, -2.6305346e-01, 1.7427567e-01, -6.5242223e-02, 1.27e-02, -9.88e-04),
    12: (-10.614, -9.3019618e-02, 3.1240475e-02, -3.323365e-03, 8.33448e-07, 4e-05, 2.28e-06, -8.01e-07),
    13: (-4.5291, -1.3396979e-01, 1.5476014e-02, -2.700396e-03, 1.84651e-04, 3.29e-06, -5.87e-07, -1.5e-08),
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
