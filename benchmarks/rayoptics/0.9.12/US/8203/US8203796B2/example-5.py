"""US8203796B2/example-5: miniature camera lens, 5 elements, 4.09 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.09 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.566, 0.55, (1.54454, 55.93)),
    (-13.551, 0.06, None),
    (6.44, 0.33, (1.63494, 23.91)),
    (1.754, 0.33, None),  # 5
    (-10.574, 0.47, (1.53071, 55.71)),
    (-3.536, 0.43, None),
    (-2.442, 0.57, (1.54454, 55.93)),
    (-1.247, 0.7, None),
    (-1.071, 0.41, (1.54454, 55.93)),  # 10
    (-4.779, 0.3, None),
    (0.0, 0.2, (1.51633, 64.14)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.118, 3.51981e-03, 3.15415e-04, 2.85742e-02, 0.0, 0.0),
    3: (-49.163, 9.91226e-02, -1.01062e-01, 1.87672e-01, 0.0, 0.0),
    4: (6.287, 4.22317e-02, -1.4276e-01, 2.38264e-01, -3.19567e-02, 0.0),
    5: (1.391, -6.20887e-02, 2.25292e-02, -9.94067e-02, 1.30287e-01, 0.0),
    7: (-3.816, 1.98999e-02, -5.49857e-02, 2.7322e-02, 1.14483e-02, 0.0),
    8: (1.87, -5.96485e-02, 1.39147e-01, -1.30303e-01, 4.49195e-02, 0.0),
    9: (-0.461, -2.79628e-03, 1.03908e-01, -3.66048e-02, 6.17661e-03, 0.0),
    10: (-1.885, 5.81773e-02, -6.68551e-03, 1.3008e-04, 8.02451e-06, 8.92094e-07),
    11: (-150.548, -1.68889e-02, 5.44836e-04, -5.25831e-04, 1.26296e-04, -1.02406e-05),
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
