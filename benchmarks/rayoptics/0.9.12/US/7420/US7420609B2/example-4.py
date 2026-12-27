"""US7420609B2/example-4: miniature camera lens, 3 elements, 5.42 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.42 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.432, 1.25, (1.58913, 61.2)),  # 1
    (4.926, 0.52, None),
    (0.0, 0.75, None),  # 3: stop
    (-2.249, 2.0, (1.5318, 56)),
    (-1.234, 0.1, None),  # 5
    (7.304, 0.85, (1.607, 27)),
    (1.966, 0.74, None),
    (0.0, 0.3, (1.51633, 64.1)),
    (0.0, 0.2, None),
    (0.0, 0.3, (1.51633, 64.1)),  # 10
    (0.0, 1.007897, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.67389, -4.8201e-04, -1.1992e-04, 6.5589e-05, -3.2615e-05, 5.2656e-06),
    2: (8.4919, 7.0383e-03, -4.8649e-03, 4.6758e-03, -1.0594e-03, 0.0),
    4: (2.23973, -3.2319e-03, -2.5449e-02, 1.18e-02, 8.6429e-03, 0.0),
    5: (-3.1315, -7.734e-02, 2.1864e-02, -7.0491e-03, 1.072e-03, -4.7128e-05),
    6: (2.60826, -3.4144e-02, 5.866e-03, -4.5776e-04, 1.2489e-05, -1.0462e-06),
    7: (-9.48188, -2.3816e-02, 2.9913e-03, -2.4494e-04, 1.285e-05, -6.9757e-07),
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
