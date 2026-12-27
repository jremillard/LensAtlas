"""USRE47027E/example-1: miniature camera lens, 5 elements, 4.831 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.831 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.922, 0.6719, (1.5346, 56.2)),  # 1: stop
    (-5.167, 0.023, None),
    (7.038, 0.387, (1.6142, 25.6)),
    (1.62, 0.556, None),
    (8.503, 0.469, (1.5346, 56.2)),  # 5
    (-50.0, 0.4395, None),
    (-1.721, 0.59, (1.5346, 56.2)),
    (-0.973, 0.12, None),
    (11.94, 0.5328, (1.5346, 56.2)),
    (1.387, 0.5, None),  # 10
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.004, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.9, 1.43e-02, -1.08e-02, 5.887e-03, -2.142e-03, -1.326e-03, -3.454e-03),
    2: (-104.7, 9.432e-03, 1.86e-02, -3.02e-02, -1.02e-02, 7.164e-03, -1.107e-03),
    3: (14.8, -2.2e-02, 6.65e-02, -5.38e-02, 1.54e-03, -8.125e-05, 5.368e-03),
    4: (-0.559, -1.289e-01, 1.729e-01, -1.069e-01, 3.12e-02, -3.246e-03, 3.809e-03),
    5: (-300.0, -4.32e-02, -2.42e-02, 1.13e-02, 6.194e-03, 3.31e-03, -6.472e-04),
    6: (0.0, -8.46e-02, 5.24e-02, -4.56e-02, 1.72e-02, -6.281e-04, 6.879e-04),
    7: (0.41, 3.59e-02, 8.68e-02, -5.01e-02, 1.41e-02, -4.669e-04, 0.0),
    8: (-2.797, -1.37e-02, -5.428e-03, 2.02e-02, -3.985e-03, -6.448e-04, 1.466e-04),
    9: (14.901, -7.79e-02, -6.999e-03, 3.258e-03, 6.719e-04, -1.351e-05, -2.811e-05),
    10: (-10.1, -7.84e-02, 1.9e-02, -5.454e-03, 9.781e-04, -8.262e-05, 0.0),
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
