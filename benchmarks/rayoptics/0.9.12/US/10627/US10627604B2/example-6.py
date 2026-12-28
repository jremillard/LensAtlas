"""US10627604B2/example-6: wide-angle lens, 5 elements, 2.64 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 2.64 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-43.251, 0.4, (1.5348, 55.7)),  # 1
    (3.136, 1.167, None),
    (7.34, 0.4, (1.5348, 55.7)),
    (4.395, 3.585, None),
    (8.097, 4.02, (1.5348, 55.7)),  # 5
    (-2.174, -0.386, None),
    (0.0, 0.854, None),  # 7: stop
    (-134.118, 1.083, (1.5348, 55.7)),
    (-2.633, 0.098, None),
    (-3.823, 0.299, (1.6503, 21.5)),  # 10
    (6.239, 0.577, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 3.615, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-397.8, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.1951, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-1.896, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.7103, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -4.33e-03, -9.398e-04, 1.451e-04, -1.803e-05, 0.0, 0.0, 0.0),
    6: (-3.609, 1.739e-02, -1.08e-02, 2.558e-03, -2.113e-04, 0.0, 0.0, 0.0),
    8: (0.0, 6.921e-02, -2.678e-02, 1.385e-03, 3.062e-03, -7.957e-04, -2.427e-04, 7.871e-05),
    9: (-14.6, -6.612e-02, 4.812e-02, -2.804e-02, 8.764e-03, -9.62e-04, -2.261e-04, 5.85e-05),
    10: (0.0, -8.44e-03, 2.211e-02, -1.035e-02, -6.132e-04, 1.625e-03, -3.237e-04, 1.332e-05),
    11: (0.0, -6.72e-03, 2.356e-02, -1.278e-02, 2.215e-03, 3.796e-04, -1.03e-04, -6.187e-06),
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
