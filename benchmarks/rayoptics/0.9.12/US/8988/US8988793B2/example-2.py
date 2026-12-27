"""US8988793B2/example-2: miniature camera lens, 5 elements, 3.976 mm, f/2.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.976 / 2.42

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.558, 0.6, (1.5346, 56)),  # 1: stop
    (-12.051, 0.068, None),
    (9.638, 0.32, (1.6142, 26)),
    (1.629, 0.25, None),
    (3.657, 0.597, (1.5346, 56)),  # 5
    (7.759, 0.43, None),
    (-17.253, 0.363, (1.6142, 26)),
    (-18.743, 0.123, None),
    (1.475, 0.707, (1.5346, 56)),
    (1.218, 0.235, None),  # 10
    (0.0, 0.3, (1.5163, 64.12)),
    (0.0, 0.689, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 7.436e-04, -1.697e-03, 3.632e-02, -4.223e-02, 0.0, 0.0, 0.0),
    2: (0.0, 5.202e-02, 1.418e-01, -3.879e-01, 2.062e-01, 0.0, 0.0, 0.0),
    3: (0.0, -3.663e-02, 2.84e-01, -6.571e-01, 3.96e-01, 0.0, 0.0, 0.0),
    4: (0.0, -1.159e-01, 3.142e-01, -4.591e-01, 2.641e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.049e-01, 1.795e-01, -1.117e-01, 2.213e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.107e-01, 1.462e-01, -2.267e-01, 2.435e-01, -1.238e-01, 2.546e-02, -1.262e-03),
    7: (0.0, 1.915e-01, -2.62e-01, 1.558e-01, -5.362e-02, -1.039e-02, 1.172e-02, -1.809e-03),
    8: (0.0, 6.708e-03, 3.015e-02, -4.305e-02, 1.452e-02, -3.583e-03, 1.332e-03, -2.117e-04),
    9: (-4.937, -3.147e-01, 1.677e-01, -4.332e-02, 1.805e-03, 8.019e-04, 1.304e-04, -4.485e-05),
    10: (-4.122, -1.684e-01, 8.59e-02, -3.445e-02, 9.084e-03, -1.696e-03, 2.153e-04, -1.435e-05),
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
