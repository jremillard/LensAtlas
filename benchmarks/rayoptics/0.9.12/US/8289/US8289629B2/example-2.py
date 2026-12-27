"""US8289629B2/example-2: miniature camera lens, 4 elements, 3.7 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 3.7 / 2.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.152, 0.91, (1.5283, 56.45)),  # 1
    (-2.0226, 0.25, (1.6402, 23.38)),
    (-11.9286, 0.1, None),
    (0.0, 0.28, None),  # 4: stop
    (-4.3878, 1.11, (1.5886, 30.21)),  # 5
    (-1.0851, 0.62, None),
    (-1.059, 0.38, (1.6412, 23.9)),
    (10.2956, 0.3, None),
    (0.0, 0.55, (1.5183, 64.14)),
    (0.0, 0.3, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-1.8517, 9.4524e-03, -2.1465e-03, -2.9327e-03, 0.0),
    2: (-3.4376, 1.1164e-02, -1.6374e-02, -8.0226e-03, 0.0),
    3: (-5.2611, -1.9814e-02, -2.4063e-03, -1.1128e-02, 0.0),
    5: (22.5764, -8.7862e-02, -5.6463e-02, -7.0974e-02, 0.0),
    6: (-2.484, -1.3771e-01, 3.5169e-03, -2.4686e-02, 0.0),
    7: (-2.5131, -1.1306e-01, -2.0534e-02, 6.4892e-03, 5.3082e-04),
    8: (-232.0398, -3.2599e-02, 7.1004e-03, -9.0718e-04, 3.4309e-05),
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
