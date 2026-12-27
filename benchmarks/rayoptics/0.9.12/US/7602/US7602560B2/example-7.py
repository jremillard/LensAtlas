"""US7602560B2/example-7: miniature camera lens, 3 elements, 2.79 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.79 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.93, 0.58, (1.58913, 61.2)),  # 1: stop
    (1.456, 0.51, None),
    (11.508, 0.65, (1.58913, 61.2)),
    (3.41, 0.2, None),
    (1.344, 0.62, (1.58913, 61.2)),  # 5
    (1.449, 0.28, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.095007, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-2.4835, 3.6709e-01, 7.678e-01, -4.8056e+00, 1.6643e+01, -2.164e+01, 0.0),
    2: (1.5593, 1.902e-01, 1.1263e+00, -8.3414e+00, 4.148e+01, -5.8489e+01, 0.0),
    3: (19.372, -1.2032e-01, 1.1032e-01, -5.9089e-01, 7.0145e-01, -1.7506e-01, 0.0),
    4: (-20.73, -2.9515e-01, 3.6389e-01, -4.1975e-01, 1.9781e-01, -3.2785e-02, 0.0),
    5: (-10.814, -9.4707e-02, -1.7183e-01, 1.2175e-01, -3.3532e-02, -1.9614e-02, 6.6223e-03),
    6: (-10.439, -2.2606e-02, -7.9629e-02, 2.4979e-02, -3.8435e-03, 2.2993e-03, -7.5329e-04),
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
