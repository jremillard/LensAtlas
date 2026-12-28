"""US8416510B2/table-5: wide-angle lens, 6 elements, 1.691 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.691 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.4, 0.9, (1.58913, 61.2)),  # 1
    (3.5, 2.0, None),
    (145.694, 0.7, (1.58913, 61.2)),
    (2.226, 1.71, None),
    (-4.641, 1.4, (1.6142, 26)),  # 5
    (-2.889, 1.15, None),
    (0.0, 0.05, None),  # 7: stop
    (-7.445, 1.3, (1.497, 81.6)),
    (-2.559, 0.1, None),
    (9.565, 2.0, (1.6968, 55.5)),  # 10
    (-2.116, 0.6, (1.80518, 25.5)),
    (-7.339, 0.7, None),
    (0.0, 0.7, (1.51633, 64.1)),
    (0.0, 2.6282, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (3.219877, -1.139024e-02, -7.093122e-04, 1.037022e-03, 1.171623e-04),
    6: (-3.522369, -9.112171e-03, 4.321147e-04, 7.222161e-04, 6.192127e-05),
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
