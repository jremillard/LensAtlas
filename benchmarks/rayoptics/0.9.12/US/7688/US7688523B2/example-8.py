"""US7688523B2/example-8: miniature camera lens, 4 elements, 5.842 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 5.842 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (3.781, 1.4, (1.5305, 55.7)),
    (-2.958, 0.3, None),
    (-5.603, 0.44, (1.632, 23.4)),
    (3.902, 0.75, None),  # 5
    (2.978, 0.72, (1.632, 23.4)),
    (4.997, 0.98, None),
    (2.369, 0.8, (1.5305, 55.7)),
    (1.832, 0.8, None),
    (0.0, 0.1, (1.5163, 64.1)),  # 10
    (0.0, 0.71, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.53288, -1.8069e-02, -4.9616e-03, -1.7656e-03, 0.0, 0.0),
    3: (-5.3138, -3.4073e-02, 8.5916e-03, -2.966e-03, 0.0, 0.0),
    4: (10.081, -6.815e-03, 4.2222e-02, -1.3918e-02, 2.1307e-03, 0.0),
    5: (1.5342, -4.1071e-02, 4.064e-02, -1.5348e-02, 4.1368e-03, -5.4236e-04),
    6: (-4.5664, -6.0623e-03, 2.3874e-03, -7.4945e-04, 1.1809e-04, -4.843e-06),
    7: (-29.079, -2.2034e-03, 1.0584e-03, -4.2759e-04, 6.6074e-05, -3.9e-07),
    8: (-5.4077, -5.2344e-02, 4.949e-04, 4.5722e-04, 1.7745e-05, -2.718e-06),
    9: (-3.8618, -3.7068e-02, 3.5887e-03, -3.1961e-04, 2.7088e-05, -1.157e-06),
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
