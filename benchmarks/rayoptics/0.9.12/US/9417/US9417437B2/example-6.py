"""US9417437B2/example-6: miniature camera lens, 4 elements, 0.897 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.897 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.60416, 1.12865, (1.7725, 49.6)),  # 1
    (2.6, 1.84279, None),
    (-1.24381, 0.59999, (1.53391, 55.89)),
    (1.01729, 0.15, None),
    (0.7684, 1.12811, (1.61399, 25.53)),  # 5
    (9298.17369, 0.13761, None),
    (0.0, 0.22273, None),  # 7: stop
    (-173.69331, 1.61236, (1.53391, 55.89)),
    (-0.91526, 1.3708, None),
    (0.0, 0.8, (1.5168, 64.2)),  # 10
    (0.0, 0.02525, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    3: (-1.0, 3.4010248e-01, -1.0306111e-01, 7.4867139e-03, -1.3392857e-03, -2.8864402e-03, 1.5490655e-03, 2.5475127e-04, -1.9386788e-05, -1.2872725e-06, -1.7902868e-06, -1.4973753e-06, -5.3245522e-07, -5.0870445e-07, -2.9945676e-07, -1.2526217e-07, -7.2098014e-08, -3.9532702e-08, 5.3885163e-08),
    4: (-1.0, 3.5717345e-01, -7.1248556e-01, 3.5809611e-01, 5.9366551e-01, 9.5266332e-02, -1.9797731e-01, -1.371842e-01, 1.5517618e-01, -8.4128594e-02, -1.123184e-01, -8.3661126e-02, -1.3833416e-01, -1.0450107e-02, 5.878936e-02, 1.1019828e-01, 6.1181762e-02, 5.4388271e-02, -9.4281034e-02),
    5: (-1.0, 1.1942906e-01, -4.9529291e-01, 3.9751785e-01, 2.2522066e-01, -1.4090959e-01, 4.6834062e-01, -1.3491489e-01, -5.7751053e-02, -1.3463947e-01, -4.5494233e-02, -1.8503788e-01, 3.9359124e-02, 7.7110283e-02, 1.2061686e-01, 1.2599472e-01, 6.6458159e-02, -4.5807396e-02, -2.0322533e-01),
    6: (-1.0, -1.037667e-01, 3.5384739e-01, 5.2921637e-02, -8.1247249e-02, 3.4761383e-01, -6.729699e-01, -4.020974e-01, -8.6537136e-01, 6.7695118e-01, 1.1167748e+00, 7.6702869e-01, 1.5617873e+00, 1.9353874e+00, -3.1679493e+00, 2.3902163e+00, -6.0115454e+00, -2.7222782e+01, 2.921042e+01),
    8: (-1.0, -4.8089399e-02, 7.8973458e-01, -7.7413889e+00, 2.7622387e+01, -5.2798777e+01, 9.5610812e+01, -3.2772255e+02, 6.9739811e+02, 7.2772866e+02, -6.6929161e+03, 1.1491679e+04, -4.5164167e+03, 4.6941223e+03, -3.2712017e+04, 1.8588884e+04, 7.7905791e+04, -1.1794492e+05, 4.8268365e+04),
    9: (-1.0, 1.5377001e-01, -8.0715651e-01, 2.4579215e+00, -3.8436363e+00, 1.7884375e+00, 9.7704113e-01, 1.0893018e+00, -1.5115746e+00, -4.7075186e+00, 6.3675607e+00, -1.5557889e+00, 5.4721304e-02, -6.1052912e-01, 3.2360271e-02, -3.5849326e-01, 6.9288132e-01, -2.3645629e-01, -4.556756e-03),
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
