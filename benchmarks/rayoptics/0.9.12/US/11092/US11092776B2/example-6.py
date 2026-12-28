"""US11092776B2/example-6: wide-angle lens, 5 elements, 1 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1 / 2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1
    (12.9976, 1.0, (1.713, 53.94)),
    (2.8256, 2.1338, None),
    (3.6033, 0.8, (1.544, 55.86)),
    (1.1297, 1.4, None),  # 5
    (-11.4792, 0.8, (1.821, 24.06)),
    (-3.3856, 1.1256, None),
    (0.0, 0.6114, None),  # 8: stop
    (2.4908, 1.4606, (1.544, 55.86)),
    (-0.7488, 0.0581, None),  # 10
    (-0.6604, 0.4, (1.661, 20.37)),
    (-1.4414, 0.5119, None),
    (0.0, 0.61, (1.517, 64.17)),
    (0.0, 1.4327, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    4: (0.0, 5.842853e-03, -7.611378e-03, 8.252052e-04, -3.06591e-05, 0.0, 0.0, 0.0),
    5: (-1.992806, 1.497577e-01, -4.207712e-02, -2.727858e-04, 9.548386e-04, 0.0, 0.0, 0.0),
    9: (0.0, -1.690291e-02, 7.807804e-02, -1.76685e-01, 2.185477e-01, -1.692386e-01, 5.043862e-02, 0.0),
    10: (-1.044869, 5.339427e-01, -3.874266e-01, -3.756587e-01, 8.304656e-01, -5.676829e-01, 1.715039e-01, -1.811591e-02),
    11: (-0.9940344, 7.236983e-01, -8.645318e-01, 5.117689e-01, -8.780983e-02, -1.289375e-02, 3.58049e-03, 0.0),
    12: (-0.6147027, 1.939836e-01, -2.077559e-01, 2.411006e-01, -1.563092e-01, 5.930061e-02, -8.858233e-03, 0.0),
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
