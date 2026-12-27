"""US9753248B2/example-5: camera lens, 5 elements, 4.63 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.63 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.6304, 1.15, (1.755, 52.3)),  # 1
    (3.063, 2.3097, None),
    (7.471, 3.7511, (1.83481, 42.7)),
    (-6.423, -0.1, None),
    (0.0, 1.9999, None),  # 5: stop
    (-2.4341, 0.74, (1.6336, 23.6)),
    (6.2965, 0.15, None),
    (4.1942, 1.756, (1.53156, 55.1)),
    (-6.3387, 0.2285, None),
    (3.5998, 1.7801, (1.53156, 55.1)),  # 10
    (0.0, 3.0, None),
    (0.0, 1.1, (1.5168, 64.2)),
    (0.0, 1.6116, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, -5.6104985e-03, 1.1559937e-02, 7.3011842e-04, -1.0560347e-03, -2.7673189e-04, 1.0313097e-04, 5.7837474e-05, -3.3475651e-05),
    7: (-1.0, -1.6790467e-02, -7.7088238e-04, 2.2151459e-03, -2.0487645e-04, 2.4026798e-05, -1.5786419e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, -1.1643761e-02, 4.8746791e-03, -4.0422405e-04, -2.067183e-04, -8.9857736e-05, 2.0958762e-05, 5.0895465e-05, -1.6871316e-05),
    9: (0.1977018, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, -1.1237502e-03, -7.8006806e-03, 1.0641584e-03, 3.1765316e-04, -1.0885807e-04, 9.4126869e-06, 0.0, 0.0),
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
