"""US7602560B2/example-6: miniature camera lens, 3 elements, 2.81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.81 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.877, 0.63, (1.58913, 61.2)),  # 1: stop
    (1.53, 0.28, None),
    (-8.589, 0.51, (1.80518, 25.4)),
    (4.626, 0.22, None),
    (1.639, 0.82, (1.58913, 61.2)),  # 5
    (2.894, 0.3, None),
    (0.0, 0.4, (1.51633, 64.1)),
    (0.0, 0.186642, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-1.5561, 2.9416e-01, 4.7112e-01, -1.579001e+00, 4.4991e+00, -2.8412e+00, 0.0),
    2: (6.1732, 8.162e-03, -6.5049e-01, 7.4033e+00, -3.7349e+01, 7.1823e+01, 0.0),
    3: (30.0, -2.7495e-01, -6.1904e-01, 4.2608e+00, -1.4797e+01, 9.3651e+00, 0.0),
    4: (9.3248, -5.0168e-01, 8.8234e-01, -9.9633e-01, 5.6888e-01, -1.1801e-01, 0.0),
    5: (-12.286, -2.5588e-01, 1.3482e-01, 1.3386e-02, -3.0946e-02, 9.3373e-03, -8.0268e-04),
    6: (-9.6224, -1.2914e-01, 5.7618e-03, 9.8605e-03, -7.0953e-03, 2.0401e-03, -1.2554e-04),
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
