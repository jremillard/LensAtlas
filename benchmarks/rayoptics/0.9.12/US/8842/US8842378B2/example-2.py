"""US8842378B2/example-2: miniature camera lens, 4 elements, 4.743 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.743 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.663, 0.6357, (1.5247, 56.2)),
    (-5.76, 0.1, None),
    (-2.631, 0.28, (1.585, 29)),
    (-100.0, 1.0989, None),  # 5
    (-1.682, 0.5597, (1.585, 29)),
    (-1.943, 0.05, None),
    (1.53, 0.5772, (1.5247, 56.2)),
    (1.301, 0.7, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 0.9908, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.158218, -2.443693e-02, -4.39244e-02, 5.723048e-02, -9.506118e-02, 0.0, 0.0, 0.0),
    3: (-47.90985, -4.674993e-02, -8.525632e-02, 3.37496e-02, 1.214815e-02, 0.0, 0.0, 0.0),
    4: (0.0, 6.14421e-03, -7.08952e-02, 2.941188e-03, 7.248592e-02, 5.730934e-02, -9.076456e-03, -3.704716e-02),
    5: (0.0, 2.446296e-02, -1.10004e-02, -2.055485e-02, 1.198287e-02, 5.167391e-02, 4.25975e-02, -7.234741e-02),
    6: (-7.371656, -1.006393e-01, -6.249011e-02, -2.699109e-02, -5.240785e-02, -2.755751e-02, 1.471831e-02, 7.61302e-03),
    7: (0.7772284, 2.372029e-02, -8.258576e-04, -2.139467e-02, 2.494698e-03, 2.103248e-03, 7.043756e-04, 5.062604e-04),
    8: (-3.766188, -1.368176e-01, 3.151324e-02, 5.962702e-04, -1.075255e-03, -4.577329e-05, 3.324458e-05, -1.178042e-06),
    9: (-2.969849, -1.365649e-01, 4.018573e-02, -5.391275e-03, -3.644221e-04, 1.206243e-04, -7.498908e-06, -2.564202e-06),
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
