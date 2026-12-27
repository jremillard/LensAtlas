"""US9036275B2/example-1: miniature camera lens, 5 elements, 3.76 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.76 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (1.518, 0.64, (1.5447, 56.2)),
    (-1000.0, 0.05, None),
    (1000.0, 0.27, (1.6347, 23.9)),
    (3.261, 0.37, None),  # 5
    (2.824, 0.32, (1.6347, 23.9)),
    (2.95, 0.47, None),
    (-6.525, 0.59, (1.5447, 56.2)),
    (-1.101, 0.3, None),
    (-2.051, 0.45, (1.5305, 55.7)),  # 10
    (2.041, 0.29, None),
    (0.0, 0.25, (1.5163, 64.1)),
    (0.0, 0.396922, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-0.29027, -8.2313e-03, -8.1388e-03, -5.1285e-02, 2.968e-02, 1.4629e-02, -9.0037e-02),
    3: (30.0, -3.1504e-02, -8.1896e-02, 2.207e-02, -4.0338e-02, -2.8723e-02, 2.7019e-02),
    4: (-30.0, 2.9457e-02, 4.2102e-02, -7.3497e-02, 1.6392e-02, 4.1296e-02, 5.0101e-03),
    5: (-23.076, 1.1688e-01, 6.485e-02, -4.2136e-02, 8.056e-03, 5.4432e-02, 4.5283e-03),
    6: (-10.345, -1.3848e-01, 1.9916e-02, -3.5742e-03, -3.1539e-02, 2.2239e-02, -1.4677e-02),
    7: (-8.952, -1.026e-01, -1.5702e-02, 1.4854e-02, -3.2073e-03, -7.7848e-03, 6.762e-03),
    8: (14.64, 3.9661e-03, 1.8337e-02, -2.3554e-02, -1.5677e-03, 4.4238e-03, -5.3943e-04),
    9: (-2.5327, 2.3128e-02, 3.5049e-02, -1.1184e-02, -4.1345e-04, 3.1353e-04, -2.0704e-05),
    10: (-8.7569, -5.1776e-02, 1.9266e-02, 1.0403e-05, -4.5571e-04, -9.6053e-06, 7.2089e-06),
    11: (-11.328, -6.4293e-02, 1.8975e-02, -4.0948e-03, 3.56e-04, -1.0395e-05, 7.3044e-07),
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
