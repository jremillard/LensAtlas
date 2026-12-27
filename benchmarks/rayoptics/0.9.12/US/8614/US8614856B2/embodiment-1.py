"""US8614856B2/embodiment-1: miniature camera lens, 4 elements, 4.559 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.559 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.744, 0.632, (1.5247, 56.2)),  # 1: stop
    (-4.299, 0.031, None),
    (-181.071, 0.35, (1.6142, 25.6)),
    (2.333, 0.85, None),
    (-1.434, 0.614, (1.5441, 56)),  # 5
    (-0.862, 0.068, None),
    (-1677000.0, 0.619, (1.5247, 56.2)),
    (1.659, 0.5, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 1.347, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.037, -2.775e-02, -1.855e-02, -5.349e-02, 4.01e-02, -6.362e-02, 0.0, 0.0),
    2: (0.698, 2.256e-02, -6.895e-02, -8.736e-02, 1.2462e-01, -6.803e-02, 0.0, 0.0),
    3: (15510.0, 5.477e-02, -1.015e-02, -6.907e-02, 1.1275e-01, -3.314e-02, 0.0, 0.0),
    4: (0.098, 3.851e-02, 4.6e-02, -6.666e-03, -2.719e-03, 1.068e-02, 0.0, 0.0),
    5: (0.017, 8.349e-03, -7.57e-02, 1.5322e-01, -9.936e-03, -2.095e-02, 0.0, 0.0),
    6: (-3.259, -2.1165e-01, 1.3221e-01, -7.35e-02, 5.133e-02, -1.016e-03, -5.183e-03, 0.0),
    7: (706900000000.0, -7.219e-02, -9.108e-03, 4.658e-02, -3.486e-02, 1.055e-02, -1.131e-03, 0.0),
    8: (-13.518, -1.113e-01, 5.642e-02, -2.885e-02, 1.081e-02, -2.899e-03, 4.632e-04, -3.321e-05),
    10: (0.05477, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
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
