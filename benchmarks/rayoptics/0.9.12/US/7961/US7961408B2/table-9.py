"""US7961408B2/table-9: wide-angle lens, 5 elements, 2.462 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.462 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.5368, 0.58, (1.543, 55.5)),  # 1
    (1.9734, 0.86, None),
    (7.7013, 2.03, (1.607, 27)),
    (3.1242, 0.37, None),
    (6.3582, 2.15, (1.744, 44.9)),  # 5: stop
    (-2.8769, 0.98, None),
    (4.7313, 1.59, (1.696, 55.4)),
    (-2.5846, 0.81, (1.846, 23.8)),
    (186.0, 0.98, None),
    (0.0, 0.3, (1.517, 64.1)),  # 10
    (0.0, 1.34, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (114.90755, 5.0821e-03, 6e-05),
    2: (0.55265, -5.8137e-03, 0.0),
    3: (-66.76446, -2.2212e-03, -3.77e-03),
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
