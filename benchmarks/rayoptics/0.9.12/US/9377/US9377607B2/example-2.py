"""US9377607B2/example-2: wide-angle lens, 13 elements, 10.31 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 10.31 / 4.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (56.7618, 1.7, (1.754999, 52.32)),  # 1
    (15.3482, 2.4999, None),
    (18.5184, 1.5, (1.7433, 49.33)),
    (10.972, 9.5826, None),
    (-49.5242, 1.3, (1.592824, 68.63)),  # 5
    (34.7691, 0.0999, None),
    (28.2554, 4.5, (1.882997, 40.76)),
    (-116.5319, 24.36, None),
    (0.0, 1.3, None),  # 9: stop
    (16.7654, 0.8102, (1.738, 32.26)),  # 10
    (9.3773, 3.9374, (1.730766, 40.5)),
    (83.3312, 1.75, None),
    (-55.8061, 0.7102, (1.696797, 55.53)),
    (13.0206, 3.0006, (1.496999, 81.54)),
    (124.5487, 3.92, None),  # 15
    (14.5364, 5.699, (1.497103, 81.56)),
    (-14.7753, 1.3, None),
    (326.1575, 0.91, (1.799516, 42.22)),
    (10.6383, 7.0101, (1.496999, 81.54)),
    (-83.3343, 1.0, (1.696797, 55.53)),  # 20
    (50.0, 2.0, None),
    (291.4901, 4.0, (1.6935, 53.2)),
    (-45.3124, 5.0, None),
    (0.0, 2.85, (1.516798, 64.2)),
    (0.0, 7.5846, None),  # 25
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 0.0, 7.793465e-05, 1.9486329e-05, -3.0722748e-06, -8.7609078e-08, 2.9673536e-08, -1.1031454e-09, -6.2563721e-11, 5.9372719e-12, -1.3634522e-13),
    4: (-3.3658974, 0.0, 3.4631167e-04, 1.7293869e-05, -3.9276516e-06, -2.4743933e-07, 4.2509395e-08, -4.0678069e-10, -1.3679162e-10, 7.56033e-12, -1.5529713e-13),
    12: (0.0, 8.4703295e-20, -9.1976813e-06, 9.5340086e-06, 1.2043843e-06, -9.5413842e-07, 6.6547396e-08, 2.3514533e-08, -2.7793899e-09, -1.7038285e-10, 2.4716104e-11),
    16: (0.0, 1.4985194e-19, -1.404644e-04, 2.9465353e-05, -4.8998815e-06, 1.6710067e-07, 5.9106754e-08, -6.4134141e-09, -5.091541e-11, 3.1633512e-11, -1.0215182e-12),
    17: (0.0, 0.0, 7.5375246e-05, 4.4240873e-06, 2.5220269e-06, -6.9363214e-07, 1.7314679e-08, 1.0846228e-08, -7.9548858e-10, -4.6269771e-11, 4.5923842e-12),
    22: (0.0, 1.8528846e-19, 4.1502312e-05, -5.1819967e-06, 6.9888453e-07, -9.5598381e-09, -2.0677598e-09, 2.8250219e-11, 3.7702745e-12, 5.379437e-14, -1.426891e-14),
    23: (0.0, -1.6940659e-19, 5.1571224e-05, -7.6009489e-06, 1.2296387e-06, -4.8557846e-08, -4.8485392e-09, 6.181206e-10, -1.2587034e-11, -1.4287281e-12, 5.4508773e-14),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
