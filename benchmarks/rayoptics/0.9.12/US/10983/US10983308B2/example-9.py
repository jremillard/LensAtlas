"""US10983308B2/example-9: wide-angle lens, 5 elements, 0.98 mm, f/2.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.98 / 2.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.8744, 0.9, (1.8042, 46.5)),  # 1
    (3.1241, 2.345, None),
    (47.3453, 0.8, (1.80139, 45.5)),
    (1.6767, 1.435, None),
    (10.6196, 2.0, (1.80809, 22.8)),  # 5
    (-3.9204, -0.075, None),
    (0.0, 1.0, None),  # 7: stop
    (2.8701, 0.95, (1.82115, 24.1)),
    (0.8661, 2.2, (1.61881, 63.9)),
    (-2.1039, 1.6553, None),  # 10
    (0.0, 0.7, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.32906e-03, -2.45416e-04, -4.29022e-06, 0.0, 0.0),
    4: (-0.522888, 3.8515e-04, 6.91005e-03, -1.27818e-03, 0.0, 0.0),
    8: (-0.912636, -9.63603e-03, -3.4671e-03, 2.84322e-03, -7.5278e-04, 0.0),
    9: (-1.10765, 5.5388e-02, -5.19066e-02, 1.98904e-02, -1.15014e-03, -1.09944e-03),
    10: (-0.934603, 9.91918e-04, 8.34182e-03, -4.55425e-03, 1.14295e-03, 0.0),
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
# From surface 10, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[9:-1])
)
print(json.dumps(out))
