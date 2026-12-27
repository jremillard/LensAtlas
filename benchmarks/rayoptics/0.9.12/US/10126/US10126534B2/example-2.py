"""US10126534B2/example-2: wide-angle lens, 10 elements, 2.436 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.436 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.22774, 1.014, (1.85896, 22.73)),  # 1
    (3.43523, 1.299, None),
    (56.33933, 0.563, (1.53112, 55.3)),
    (3.68222, 2.681, None),
    (-8.65462, 1.014, (1.59282, 68.62)),  # 5
    (4.53857, 0.198, None),
    (5.34112, 2.253, (1.883, 40.76)),
    (-7.2946, 2.065, None),
    (0.0, 0.225, None),  # 9: stop
    (11.65462, 0.944, (1.53112, 55.3)),  # 10
    (-5.03343, 0.225, None),
    (-7.69182, 0.563, (1.804, 46.58)),
    (4.08659, 1.942, (1.497, 81.54)),
    (-5.33616, 0.225, None),
    (7.24245, 1.93, (1.53112, 55.3)),  # 15
    (-3.95944, 0.225, None),
    (-5.93963, 0.563, (1.80518, 25.42)),
    (5.2762, 2.631, (1.497, 81.54)),
    (-5.17653, 3.02, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    3: (0.0, 1.4076414e-17, 6.8384507e-02, -2.4756423e-02, -3.8784148e-03, 3.9267631e-03, -6.0952071e-05, -3.495765e-04, 2.9048234e-05, 1.6524702e-05, -2.6071062e-06),
    4: (-6.1426999, 1.7898935e-03, 7.9231683e-02, 2.8191193e-04, -2.3739399e-02, 5.757235e-03, 4.2939468e-03, -1.8832211e-03, -1.6475827e-04, 1.4435406e-04, -1.3417545e-05),
    10: (0.0, 6.3958602e-18, -8.234364e-03, -4.2078871e-03, 2.6042175e-03, -4.8755531e-03, 2.5007783e-03, 1.5703911e-03, -2.8839115e-03, 1.3431348e-03, -2.629706e-04),
    11: (0.0, 3.8748695e-17, -1.0535719e-02, 4.8814594e-04, -4.3441051e-03, 1.1291648e-03, 4.3972373e-03, -5.3191929e-03, 2.0109729e-03, -9.1331624e-05, -9.2125259e-05),
    15: (0.0, 0.0, -5.0209177e-03, 3.7504038e-04, 1.0393155e-03, -1.972511e-03, 1.2339111e-03, -1.984684e-04, -1.4303224e-04, 7.3743649e-05, -1.0321926e-05),
    16: (0.0, 8.5311857e-18, 2.3305948e-03, -2.9368184e-03, 5.5596199e-03, -5.0791019e-03, 1.7373426e-03, 3.7868812e-04, -5.1821108e-04, 1.6175624e-04, -1.7709856e-05),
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
