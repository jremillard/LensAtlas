"""US7218461B2/example-2: miniature camera lens, 3 elements, 3.89 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.89 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.174, 0.89, (1.5318, 56)),  # 1
    (2.608, 0.11, None),
    (0.0, 0.52, None),  # 3: stop
    (-1.262, 0.94, (1.5318, 56)),
    (-0.941, 0.8, None),  # 5
    (-1.054, 0.73, (1.583, 30)),
    (-2.926, 0.418203, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.046337, 2.0222e-02, -2.6098e-02, 8.643e-02, 1.1639e-02, -1.4477e-01, 1.2455e-01),
    2: (7.2035, 1.0281e-02, 1.5945e-02, 1.3162e-01, -4.5934e-01, -5.779e-04, 0.0),
    4: (1.5762, -1.6519e-01, -2.3168e-01, 9.2563e-01, -2.0359e+00, 8.7263e-01, 0.0),
    5: (-2.1435, -2.2005e-01, 8.4845e-02, -4.922e-02, 9.8624e-03, 1.4301e-02, 0.0),
    6: (-1.3546, 1.098e-01, -1.5939e-02, 6.0548e-04, -1.4235e-04, 8.4929e-05, -9.5326e-06),
    7: (-15.362, -6.3874e-02, 2.3641e-02, -5.0596e-03, 3.8773e-04, 2.3086e-05, -3.1329e-06),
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
