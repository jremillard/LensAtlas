"""US9453988B2/example-5: camera lens, 6 elements, 4.82 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.82 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (18.9955, 0.9, (1.755, 52.3)),  # 1
    (3.6551, 2.79976, None),
    (7.9209, 3.80004, (1.83481, 42.7)),
    (-7.8101, 0.2, None),
    (0.0, 0.8001, None),  # 5: stop
    (-4.8193, 1.2705, (1.6336, 23.6)),
    (131.9058, 2.0, (1.53114, 55.4)),
    (-4.2259, 0.22002, None),
    (6.9079, 2.85495, (1.53114, 55.4)),
    (-3.83, 1.10002, (1.6336, 23.6)),  # 10
    (29.9979, 1.0, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 1.86903, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -9.5471146e-04, -2.9092858e-03, -5.5037828e-04, 2.9282939e-04, 1.6364959e-04, 4.2920124e-06, -2.01401e-05, -6.5075978e-07),
    7: (-4.1504, -1.6904817e-02, -9.9659199e-03, -1.2175942e-03, 7.3771743e-04, 1.3364769e-03, 4.0298565e-04, -3.4438961e-04, 3.9939404e-05),
    8: (0.0, 0.0, 5.6374772e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-1.0, -9.0740695e-04, -9.2729786e-04, -2.1192793e-03, 1.4498944e-03, -4.1873995e-04, 5.7840005e-05, 0.0, 0.0),
    10: (-1.0, -2.4351784e-02, 3.6806225e-02, -1.8341991e-02, 5.870869e-03, -1.1283225e-03, 3.9903254e-05, 0.0, 0.0),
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
