"""US12817152B2/example-4: camera lens, 7 elements, 49.265 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 49.265 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.60506, 1.01, (1.6939, 30.73)),  # 1
    (9.44577, 4.71, (1.77079, 50.92)),
    (33.33633, 4.674, None),
    (0.0, 5.072, None),  # 4: stop
    (-15.67286, 2.58, (1.83033, 38.03)),  # 5
    (-9.65818, 1.012, (1.59521, 61.34)),
    (-16.03265, 1.009, None),
    (-10.96322, 1.0, (1.79162, 27.42)),
    (-15.69058, 10.165, None),
    (-74.80703, 2.523, (1.516, 64.38)),  # 10
    (-247.7422, 2.179, None),
    (2275982.91753, 2.361, (1.99999, 28)),
    (-236.43349, 11.808, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    8: (0.0, -1.3994655e-04, 4.6993819e-05, -3.6728987e-06, -1.1223301e-07, 3.1714169e-08, 2.7960166e-09, -5.6462516e-11, -2.1833908e-11, -2.0950501e-12, 1.4939997e-13, 1.1232784e-14, -3.2390708e-16, -9.4943616e-17, -1.216797e-17, -1.3940579e-18, -2.6937747e-19, 6.0142854e-20),
    9: (0.0, -8.7563548e-05, 3.5688529e-05, -2.786647e-06, 5.3072289e-08, 1.3863029e-08, 3.9997495e-10, -3.2924729e-11, 5.9557974e-12, 1.4929372e-13, -4.6893987e-14, -1.0254233e-14, -9.0259613e-16, -2.3520919e-16, 1.3223329e-17, 3.3777598e-18, 2.8588273e-19, -4.0556735e-20),
    10: (0.0, -1.0657827e-04, 1.6758542e-07, 2.4331604e-08, 5.6737168e-09, 9.2505847e-11, 4.5048857e-12, 2.5426224e-13, 1.6434749e-14, 1.0485518e-15, 3.5750337e-17, -1.7693429e-18, -5.4225017e-20, -1.378396e-20, -8.5710069e-22, -2.9845641e-23, 1.3345666e-24, 8.0854336e-26),
    11: (0.0, -1.0128587e-04, 7.6152551e-07, -2.6646639e-09, 3.2439262e-09, 2.1223621e-11, -1.7492312e-12, -5.1514147e-13, -1.7717187e-14, -1.8371854e-16, 9.6381076e-18, 2.1741685e-18, 9.3933725e-20, 4.349976e-21, -4.3383071e-22, -3.1523274e-23, -1.6024631e-24, 1.3653e-25),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
