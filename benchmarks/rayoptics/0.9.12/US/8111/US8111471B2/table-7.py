"""US8111471B2/table-7: miniature camera lens, 4 elements, 2.78 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.78 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.852, 0.25, (1.514, 58.1)),  # 1: stop
    (0.0, 0.3, (1.6492, 29.9)),
    (0.0, 0.05, (1.54, 33)),
    (1.927, 0.484, None),
    (-1.449, 0.557, (1.5264, 53.8)),  # 5
    (-1.31, 0.485, None),
    (1.784, 0.4, (1.547, 56)),
    (0.896, 0.265, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.115055, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.77589, -8.9634e-02, -3.6079e-01, 9.3422e-01, -4.3858e+00, 0.0, 0.0),
    4: (10.578, 7.4619e-02, 4.5346e-01, -2.2408e+00, 1.0808e+01, 0.0, 0.0),
    5: (-0.94671, -5.0836e-01, -2.7534e-01, -4.4126e-01, 4.7189e+00, -2.6483e+01, 6.0369e+01),
    6: (0.71531, -3.5633e-01, 6.9867e-01, -1.0219e+00, 5.2662e-01, 1.2897e+00, -8.0978e-01),
    7: (-23.848, -6.2334e-01, 3.7834e-01, -2.2158e-03, -5.6302e-02, 1.2837e-02, 0.0),
    8: (-6.7701, -2.4272e-01, 1.2012e-01, -5.7743e-02, 1.858e-02, -2.4483e-03, 0.0),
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
