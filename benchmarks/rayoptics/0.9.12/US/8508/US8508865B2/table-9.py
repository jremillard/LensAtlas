"""US8508865B2/table-9: miniature camera lens, 4 elements, 3.269 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.269 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.613, 0.593, (1.544, 56.1)),
    (-5.992, 0.06, None),
    (43.507, 0.346, (1.64, 23.4)),
    (2.352, 0.631, None),  # 5
    (-2.229, 0.548, (1.544, 56.1)),
    (-0.84, 0.268, None),
    (3.907, 0.388, (1.544, 56.1)),
    (0.856, 0.5, None),
    (0.0, 0.3, (1.517, 64.17)),  # 10
    (0.0, 0.4, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.80477, 4.3553e-03, -1.2756e-02, -3.6843e-02, -3.1766e-02, 0.0),
    3: (-108.47, -5.844e-02, -1.2761e-01, 1.6705e-01, -1.0195e-01, 0.0),
    4: (0.0, 4.3374e-02, -3.2744e-01, 5.0289e-01, -1.8573e-01, 0.0),
    5: (4.1238, 1.5815e-02, -1.6029e-01, 1.6373e-01, -4.0825e-02, 0.0),
    6: (-3.2239, 4.2801e-02, -1.2917e-01, 1.1601e-01, -7.9895e-02, 1.5579e-02),
    7: (-3.9619, -1.165e-01, 3.6285e-02, -2.1487e-03, 2.242e-02, -3.8709e-03),
    8: (0.59931, -2.0823e-01, 6.7769e-02, 5.8513e-03, -8.1083e-03, 1.272e-03),
    9: (-6.2852, -1.3091e-01, 5.1653e-02, -1.6715e-02, 3.251e-03, -3.1093e-04),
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
