"""US8111471B2/table-8: miniature camera lens, 4 elements, 2.46 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.46 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.946, 0.201, (1.514, 58.1)),  # 1: stop
    (0.0, 0.3, (1.6492, 29.9)),
    (0.0, 0.05, (1.514, 58.1)),
    (2.286, 0.459, None),
    (-2.341, 0.89, (1.5264, 53.8)),  # 5
    (-0.995, 0.2, None),
    (1.718, 0.4, (1.632, 23.4)),
    (0.696, 0.315, None),
    (0.0, 0.2, (1.5163, 64.1)),
    (0.0, 0.199962, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.93086, 0.0, -3.272e-01, 6.6567e-01, -1.4742e+00, 0.0, 0.0),
    4: (9.0114, 1.4931e-01, 3.9723e-01, -9.4261e-01, 6.4118e+00, 0.0, 0.0),
    5: (-8.0161, -2.6422e-01, -9.1341e-01, -3.7717e-01, 1.0403e+01, -3.2261e+01, 3.8107e+01),
    6: (-0.38908, -3.6779e-01, 7.4698e-01, -8.83e-01, 2.6488e-02, 6.9897e-01, -2.2672e-01),
    7: (-30.0, -8.4056e-01, 5.5177e-01, -1.7421e-02, -8.2653e-02, 1.7336e-02, 0.0),
    8: (-5.4862, -2.97e-01, 1.7929e-01, -8.5911e-02, 2.6154e-02, -3.4755e-03, 0.0),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
