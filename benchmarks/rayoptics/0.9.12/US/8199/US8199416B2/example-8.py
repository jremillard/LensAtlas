"""US8199416B2/example-8: wide-angle lens, 4 elements, 2.642 mm, f/2.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 3
EPD = 2.642 / 2.96

ROWS = [  # radius (0 is flat), thickness, index at the e line
    (-3.3529, 2.4175, 1.5362),  # 1
    (-3.0059, 1.2222, None),
    (0.0, 0.175, None),  # 3: stop
    (-152.2296, 1.2597, 1.59143),
    (-1.2822, 0.4067, None),  # 5
    (-0.6707, 0.35, 1.63813),
    (-1.147, 0.5266, None),
    (1.6644, 0.7541, 1.5362),
    (2.1532, 0.7592, None),
    (0.0, 0.5, 1.51825),  # 10
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    1: (-0.73713712, -9.4188727e-04, 2.3676273e-02, -4.4153439e-03, -2.2159726e-03, 5.9795195e-04, 2.0649122e-04, -9.1002022e-05, 9.2176482e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-7.1881161, 2.8791535e-03, 4.3402779e-03, -4.9563288e-03, -1.3083812e-03, 2.0574715e-03, -2.8774075e-04, -1.5257146e-04, 3.6686644e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-76177227000001.0, -6.0254009e-02, 4.2552585e-01, -1.5943992e+00, 1.6196204e+00, 1.659446e+00, -1.28732e+00, -4.1114335e+00, -3.2334286e+00, 2.8905251e+00, 1.0927551e+01, 9.8277252e+00, -4.2762269e+00, -2.0853941e+01, -1.7230033e+01, 5.5142108e+00, 2.5916162e+01, 1.0064641e+01, -1.6604163e+01),
    5: (-3.2060153, -3.4804958e-02, -2.7469277e-02, -6.3537744e-02, -3.1863947e-02, 1.5866906e-01, 3.2527472e-02, -3.3530323e-01, 1.8013413e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-2.1826928, 1.6504645e-01, -4.2104674e-01, 1.3024576e+00, -1.909898e+00, 1.906546e+00, -1.324659e+00, 4.5555244e-01, -4.2940884e-02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.2643017, 1.6301278e-01, -3.5977859e-01, 1.5684946e+00, -2.91715e+00, 3.3363971e+00, -2.280354e+00, 8.3140409e-01, -1.2463821e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-0.56902311, -5.7389315e-03, -2.6199135e-01, 4.2733318e-01, -7.868139e-01, 8.6038551e-01, -5.1143951e-01, 1.5856094e-01, -2.0054992e-02, -1.5989261e-04, -5.8226216e-06, 2.3810099e-05, 1.1115011e-05, 5.8717113e-06, -1.601863e-06, -2.8419044e-06, -8.909642e-06, 7.6157234e-06, -1.5055243e-06),
    9: (-4.2329182, -5.2860338e-03, -4.5296416e-02, 3.0704801e-03, -1.5655428e-02, 1.5411487e-02, 2.6215774e-03, -3.3657817e-03, 1.980176e-04, -5.7845106e-04, 3.0927868e-04, -2.8682663e-05, 7.0430689e-05, -2.7174893e-05, -8.556722e-06, 7.0681658e-06, -2.8640213e-06, 8.3294756e-07, -1.0036698e-07),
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
    sm.add_surface([radius, thickness, glass] if glass else [radius, thickness])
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
