"""US9897779B2/table-1: miniature camera lens, 3 elements, 0.564 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.564 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.079548, (1.535, 56.1)),  # 1: stop
    (-1.55332, 0.1, None),
    (-0.52395, 0.244898, (1.535, 56.1)),
    (-0.42801, 0.1, None),
    (0.30738, 0.322474, (1.535, 56.1)),  # 5
    (0.39315, 0.101956, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-95.705155, 3.11858e+00, -1.62181e+01, 8.52881e+02, 3.99015e+03, 4.84899e+03, -3.10112e+03),
    3: (5.57792, 7.06073e+00, -1.13314e+02, -7.96803e+01, 8.09371e+03, 4.78545e+03, 0.0),
    4: (1.226938, -7.07465e+00, 4.92155e+01, -1.2115e+02, -2.29816e+03, -8.09035e+02, 0.0),
    5: (-2.839956, 1.03387e+00, -4.75271e+00, -2.21756e+01, 3.86713e+01, 2.11717e+01, 0.0),
    6: (-0.71367, -6.42737e-04, -3.64121e+01, -1.42529e+01, 2.42787e+01, 1.14039e+03, 0.0),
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
