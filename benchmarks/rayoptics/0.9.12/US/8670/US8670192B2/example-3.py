"""US8670192B2/example-3: camera lens, 5 elements, 5.66 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.66 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-24.8732, 1.4375, (1.58913, 61.1)),  # 1
    (4.1704, 2.5882, None),
    (9.6571, 4.1894, (1.7725, 49.6)),
    (-8.0848, 0.8425, None),
    (0.0, 2.4039, None),  # 5: stop
    (-3.6498, 0.8414, (1.61396, 25.5)),
    (8.0394, 0.1803, None),
    (5.0595, 2.0273, (1.53389, 56)),
    (-6.8684, 0.2404, None),
    (8.043, 1.9232, (1.53389, 56)),  # 10
    (-17.3958, 4.8079, None),
    (0.0, 0.601, (1.5168, 64.2)),
    (0.0, 1.939, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 1.8103973e-03, -4.593792e-04, -1.5305922e-04, 4.204002e-06, 1.4878858e-05, 5.5843645e-06, -9.0963383e-06, -1.2982838e-06),
    7: (-1.0, -9.8500762e-04, -9.282615e-04, -1.4349474e-04, 2.7421138e-05, -1.5126228e-07, -5.4907272e-05, 1.7736183e-05, -2.749841e-06),
    8: (-4.1504, -5.1313165e-05, 2.0519489e-03, 2.5211976e-05, -1.9168902e-05, -7.1722144e-06, -6.2697628e-07, -3.3842052e-06, 1.4070489e-06),
    9: (-6.247, -2.7391151e-03, -2.6653303e-04, -8.2752921e-06, 1.1257296e-04, 2.230524e-05, 1.2367841e-05, 0.0, 0.0),
    10: (-1.0, -2.9066131e-03, -2.7316084e-04, -2.7034027e-05, -5.7440108e-06, 1.2514596e-05, 1.4305247e-05, 0.0, 0.0),
    11: (-1.0, 2.3667547e-03, 1.0136395e-04, -7.9998417e-05, -4.3871636e-05, 8.0042145e-06, 2.3254611e-05, 0.0, 0.0),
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
