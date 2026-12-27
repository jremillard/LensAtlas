"""US9323027B2/embodiment-1: miniature camera lens, 5 elements, 1.533 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.533 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.429, 0.6, (1.713, 53.94)),  # 1
    (2.4909, 2.2365, None),
    (-4.5243, 2.1268, (1.636, 23.89)),
    (-2.9305, 0.3965, None),
    (0.0, 0.2378, None),  # 5: stop
    (-2.8493, 1.9411, (1.532, 55.86)),
    (-2.6229, 0.1, None),
    (2.5204, 1.8121, (1.532, 55.86)),
    (-1.6702, 0.0963, None),
    (-1.4894, 0.3539, (1.636, 23.89)),  # 10
    (-6.6708, 1.0, None),
    (0.0, 0.7, (1.517, 64.2)),
    (0.0, 0.7134, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4e-03, 3e-04, -1e-04, 0.0),
    4: (0.0, 2.45e-02, -3.9e-03, 6e-04, 0.0),
    6: (9.1722, 4.82e-02, 1.33e-01, -3.702e-01, 4.559e-01),
    7: (0.4914, -5.1e-03, -8.2e-03, 2.5e-03, -4e-04),
    8: (-1.2329, -6e-04, 9e-04, -7e-04, -7e-04),
    9: (-0.1776, 1.29e-02, 2.7e-03, 1.3e-03, 3e-04),
    10: (-0.3307, 1.06e-02, 1e-02, 2.3e-03, 7e-04),
    11: (0.0, 1.88e-02, 3.3e-03, 1.3e-03, -2e-04),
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
