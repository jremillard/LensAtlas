"""US8467137B2/example-3: miniature camera lens, 5 elements, 3.758 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.758 / 2.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.694, 0.605, (1.535, 56.2)),
    (-5.188, 0.025, None),
    (11.629, 0.29, (1.614, 25.6)),
    (1.857, 0.38, None),  # 5
    (8.068, 0.49, (1.535, 56.2)),
    (7.62, 0.28, None),
    (-7.166, 0.7, (1.535, 56.2)),
    (-0.908, 0.17, None),
    (-6.939, 0.49, (1.535, 56.2)),  # 10
    (1.049, 0.43, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.501, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.549, 2.383e-02, 4.477e-03, -6.883e-02, 0.0, 0.0, 0.0),
    3: (0.0, 1.06e-01, -2.933e-01, 1.094e-01, 0.0, 0.0, 0.0),
    4: (0.0, 4.334e-02, -8.738e-02, -1.232e-01, 1.59e-01, 0.0, 0.0),
    5: (-0.5326, -7.034e-02, 2.554e-01, -3.344e-01, 2.352e-01, -5.973e-02, 0.0),
    6: (-18.75, -1.148e-01, -3.624e-03, 1.284e-01, -8.943e-02, 2.052e-02, 0.0),
    7: (0.0, -7.732e-02, -1.08e-01, 1.003e-01, -5.631e-02, 1.15e-02, 0.0),
    8: (0.0, 3.435e-02, -7.87e-02, -7.35e-02, 8.048e-02, -3.213e-02, 0.0),
    9: (-4.072, -1.299e-01, 1.6e-01, -1.711e-01, 8.84e-02, -1.531e-02, 0.0),
    10: (0.0, -1.504e-01, 5.571e-02, -5.591e-03, 0.0, 0.0, 0.0),
    11: (-7.576, -1.208e-01, 6.192e-02, -2.288e-02, 4.966e-03, -5.853e-04, 2.871e-05),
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
