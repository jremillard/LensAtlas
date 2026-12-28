"""US10310222B2/table-22: miniature camera lens, 6 elements, 4.4 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 4.4 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3375, None),  # 1
    (0.0, -0.3375, None),  # 2: stop
    (2.3459, 0.6195, (1.545, 56)),
    (7.2284, 0.2541, None),
    (3.7977, 0.2531, (1.64, 23.5)),  # 5
    (1.8829, 0.1579, None),
    (3.555, 0.6792, (1.545, 56)),
    (-26.8468, 0.5691, None),
    (-11.042, 0.4104, (1.545, 56)),
    (7.1303, 0.1084, None),  # 10
    (1.4654, 0.5245, (1.545, 56)),
    (3.9574, 0.6151, None),
    (2.0521, 0.4601, (1.545, 56)),
    (1.1763, 0.3087, None),
    (0.0, 0.21, (1.517, 64.2)),  # 15
    (0.0, 0.6, None),
    (0.0, -0.001256, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (0.0, -1.06226e-03, 7.06466e-03, -4.66079e-03, 1.44582e-03, 1.18841e-03, -6.83263e-04, 0.0, 0.0, 0.0),
    4: (0.0, -3.61474e-02, 2.67307e-02, -2.19697e-03, -1.70717e-02, 1.39853e-02, -4.46254e-03, 0.0, 0.0, 0.0),
    5: (0.0, -2.25413e-01, 1.8365e-01, -1.03653e-01, 2.26831e-02, 5.39126e-03, -4.16224e-03, 0.0, 0.0, 0.0),
    6: (0.0, -2.45604e-01, 1.98582e-01, -1.35435e-01, 5.49646e-02, -1.12228e-02, 5.6164e-04, 0.0, 0.0, 0.0),
    7: (0.0, -2.85389e-02, -2.98749e-02, 4.89028e-02, -5.38289e-02, 2.68919e-02, -4.78723e-03, 0.0, 0.0, 0.0),
    8: (0.0, -1.13736e-02, 5.8615e-03, -1.80924e-02, 8.78509e-03, -2.77471e-03, 5.14349e-04, 0.0, 0.0, 0.0),
    9: (0.0, -6.26081e-02, 8.14163e-02, -8.24328e-02, 5.30866e-02, -1.77754e-02, 2.44278e-03, 8.97803e-05, -4.93506e-05, 0.0),
    10: (0.0, -3.3196e-01, 2.76593e-01, -1.74253e-01, 7.62924e-02, -1.86491e-02, 2.40198e-03, -2.45692e-04, 2.67785e-05, 0.0),
    11: (-1.0, -1.38066e-01, 8.11898e-02, -6.66585e-02, 2.35452e-02, -4.49376e-04, -1.86238e-03, 4.37935e-04, -3.0259e-05, 0.0),
    12: (0.0, 1.48447e-01, -1.36567e-01, 4.22347e-02, -2.0971e-03, -2.66664e-03, 9.02182e-04, -1.33672e-04, 9.61698e-06, -2.63847e-07),
    13: (-1.0, -2.57283e-01, 6.62976e-02, 3.32949e-02, -3.83968e-02, 1.58963e-02, -3.54139e-03, 4.46148e-04, -2.99026e-05, 8.28153e-07),
    14: (-1.0, -3.23139e-01, 1.75111e-01, -7.37215e-02, 2.2127e-02, -4.65544e-03, 6.72277e-04, -6.29814e-05, 3.41149e-06, -8.04407e-08),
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
