"""US8111471B2/table-6: miniature camera lens, 4 elements, 2.75 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.75 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.877, 0.242, (1.514, 58.1)),  # 1: stop
    (0.0, 0.3, (1.6492, 29.9)),
    (0.0, 0.05, (1.514, 58.1)),
    (1.924, 0.506, None),
    (-1.512, 0.538, (1.5264, 53.8)),  # 5
    (-1.323, 0.499, None),
    (1.505, 0.4, (1.632, 23.4)),
    (0.823, 0.265, None),
    (0.0, 0.3, (1.5163, 64.1)),
    (0.0, 0.111197, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.7516, -6.9312e-02, -3.0162e-01, 5.7902e-01, -2.5287e+00, 0.0, 0.0),
    4: (10.091, 8.1654e-02, 3.0135e-01, -1.5402e+00, 7.7679e+00, 0.0, 0.0),
    5: (-0.46562, -4.8486e-01, -5.1244e-01, 4.5175e-02, 6.0681e+00, -3.7256e+01, 7.2437e+01),
    6: (0.74923, -4.2849e-01, 7.2937e-01, -1.0055e+00, 3.3094e-01, 1.1197e+00, -3.2574e-01),
    7: (-16.759, -6.2532e-01, 3.6215e-01, 3.3901e-04, -5.4081e-02, 1.2256e-02, 0.0),
    8: (-7.0066, -2.5128e-01, 1.2397e-01, -5.6186e-02, 1.7834e-02, -2.4093e-03, 0.0),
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
