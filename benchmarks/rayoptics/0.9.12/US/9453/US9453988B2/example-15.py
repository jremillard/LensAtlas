"""US9453988B2/example-15: camera lens, 6 elements, 4.54 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.54 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (19.9694, 0.9, (1.755, 52.3)),  # 1
    (3.1572, 2.70954, None),
    (10.2261, 3.35, (1.804, 46.6)),
    (-6.2078, -0.1, None),
    (0.0, 1.46336, None),  # 5: stop
    (-46.5322, 0.7, (1.6336, 23.6)),
    (3.5526, 0.6, None),
    (5.2381, 2.45993, (1.53114, 55.4)),
    (-6.923, 0.18, None),
    (6.1309, 2.35, (1.53114, 55.4)),  # 10
    (-14.9534, 0.72002, None),
    (-7.4084, 0.7, (1.6336, 23.6)),
    (0.0, 0.05, None),
    (0.0, 1.0, (1.5168, 64.2)),
    (0.0, 2.72831, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (0.0, 7.3750729e-03, -4.4875234e-02, 8.7711092e-03, 8.0823039e-03, -4.0228541e-03, 5.2434158e-04, 0.0, 0.0),
    7: (-1.0, -2.3059247e-03, -3.4442646e-02, -1.5084118e-03, 1.4113649e-02, -5.814228e-03, 6.3610471e-04, 7.7273291e-05, -1.4400348e-05),
    8: (0.0, 0.0, -4.3404856e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, 0.0, 2.3409448e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-1.0, 2.805183e-03, -8.1637011e-03, 7.6343195e-03, -4.0411693e-03, 9.9029413e-04, -7.8841258e-05, 0.0, 0.0),
    11: (0.0, 4.2705018e-03, -1.0783004e-02, 6.8119171e-03, -3.0809802e-03, 7.3972472e-04, -3.2625399e-05, 0.0, 0.0),
    12: (-1.0, -1.4673569e-02, 1.7277556e-02, -1.499768e-02, 4.5033208e-03, -2.0173478e-04, -8.000466e-05, 0.0, 0.0),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
