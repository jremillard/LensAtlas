"""US7420609B2/example-1: miniature camera lens, 3 elements, 3.81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.81 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.818, 1.0, (1.5318, 56)),  # 1
    (3.713, 0.25, None),
    (0.0, 0.62, None),  # 3: stop
    (-1.687, 1.22, (1.5318, 56)),
    (-0.9, 0.1, None),  # 5
    (6.8, 0.78, (1.583, 30)),
    (1.534, 1.646927, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.91572, -3.857e-03, 1.1925e-03, 1.5434e-03, -1.0585e-03, 0.0),
    2: (1.9004, 1.4293e-03, 6.6467e-02, -1.0545e-01, -2.101e-02, 0.0),
    4: (-0.19422, -2.567e-02, -2.352e-01, 3.4025e-01, -7.1481e-02, 0.0),
    5: (-2.8233, -2.1793e-01, 1.3119e-01, -8.5911e-02, 2.6341e-02, 6.505e-04),
    6: (-9.7657, -6.2544e-02, 3.0029e-02, -4.5729e-03, -2.419e-04, 5.366e-05),
    7: (-1.0932, -6.9262e-02, 1.6497e-02, -1.8007e-03, -1.619e-05, 1.1347e-06),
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
