"""USRE46034E/example-4: miniature camera lens, 5 elements, 3.848 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.848 / 2.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.566, 0.55, (1.5247, 56.2)),
    (-7.023, 0.15, None),
    (-3.536, 0.3, (1.6142, 26)),
    (-19.676, 0.28, None),  # 5
    (-1.837, 0.28, (1.5247, 56.2)),
    (-6.033, 0.36, None),
    (3.302, 0.85, (1.5247, 56.2)),
    (-1.614, 0.3, None),
    (-2.639, 0.33, (1.585, 29)),  # 10
    (2.922, 0.3, None),
    (0.0, 0.5, (1.51633, 64.12)),
    (0.0, 0.531, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1514551, 2.041462e-02, -2.332746e-02, 0.0, 0.0),
    3: (0.04107515, 5.196393e-03, -3.559135e-02, 0.0, 0.0),
    5: (89.17948, -2.298304e-02, 1.782019e-02, 0.0, 0.0),
    6: (-2.682345, -1.244876e-02, -4.412886e-02, -8.375465e-03, 5.365573e-02),
    7: (-12.11874, 4.641584e-03, 1.781682e-02, 1.808663e-02, 1.095189e-02),
    8: (-19.15006, -2.420006e-02, -6.347979e-03, -8.744578e-04, 8.120666e-04),
    9: (0.0647273, 1.202224e-01, -3.910233e-02, 1.241952e-02, 4.587975e-05),
    10: (1.948054, 3.123665e-02, -3.881734e-02, 1.645138e-02, -2.866062e-03),
    11: (1.218782, -9.899569e-02, 7.341671e-03, -9.793363e-04, -3.286655e-04),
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
