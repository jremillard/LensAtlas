"""US7474478B2/example-6: miniature camera lens, 4 elements, 4.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.7 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.207, 0.94, (1.5318, 56)),  # 1: stop
    (-6.312, 0.1, None),
    (-1726.15, 0.56, (1.583, 30)),
    (2.433, 0.63, None),
    (-5.047, 1.16, (1.5318, 56)),  # 5
    (-1.283, 0.1, None),
    (4.211, 0.7, (1.5318, 56)),
    (1.16, 0.55, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.810381, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.9808, 1.6301e-02, 1.66971e-02, -8.83407e-03, -3.3911e-03, 0.0),
    2: (-5.10353, 2.24977e-02, 1.28009e-02, 1.98675e-03, -5.83842e-03, 0.0),
    3: (-30.0, -8.55284e-03, 1.70462e-02, -2.40422e-03, 6.84641e-05, 0.0),
    4: (0.283551, -1.11127e-02, -5.42827e-03, 7.69976e-03, 1.03839e-04, -5.08299e-04),
    5: (4.61732, 5.32065e-02, -3.03552e-02, 1.11712e-02, -7.20855e-04, -7.03063e-05),
    6: (-4.41668, -5.35561e-02, 3.23473e-02, -1.76804e-02, 7.13447e-03, -9.50534e-04),
    7: (-8.26093, -8.52604e-02, 1.78954e-02, -6.42071e-04, -1.06989e-04, 6.36207e-06),
    8: (-5.6888, -5.78043e-02, 1.21245e-02, -2.06033e-03, 1.97055e-04, -7.36178e-06),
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
