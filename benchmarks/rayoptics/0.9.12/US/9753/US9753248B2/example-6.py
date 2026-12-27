"""US9753248B2/example-6: camera lens, 5 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.9764, 1.15, (1.755, 52.3)),  # 1
    (3.0503, 2.17, None),
    (7.518, 3.9, (1.83481, 42.7)),
    (-6.2318, -0.1, None),
    (0.0, 2.02, None),  # 5: stop
    (-2.4707, 0.74, (1.6336, 23.6)),
    (6.493, 0.15, None),
    (4.244, 1.76, (1.53114, 55.4)),
    (-6.0476, 0.27, None),
    (3.7628, 1.78, (1.53114, 55.4)),  # 10
    (0.0, 3.5, None),
    (0.0, 1.4, (1.5168, 64.2)),
    (0.0, 0.9056, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -4.9586569e-03, 1.0823754e-02, 6.1268923e-04, -1.0396025e-03, -2.584586e-04, 1.0907008e-04, 5.6917496e-05, -3.7765952e-05),
    7: (-1.0, -1.5362872e-02, -3.1531385e-04, 2.2613884e-03, -2.3044412e-04, -1.3816268e-05, -1.5623971e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1550375e-02, 4.9063863e-03, -3.8403142e-04, -2.1218225e-04, -9.9440351e-05, 1.7576244e-05, 4.9050452e-05, -1.6379459e-05),
    9: (1.0314934, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -7.1794512e-04, -7.6284543e-03, 1.076366e-03, 2.7782644e-04, -1.2290478e-04, 1.590593e-05, 0.0, 0.0),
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
