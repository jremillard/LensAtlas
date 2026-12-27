"""US8941772B2/embodiment-6: miniature camera lens, 4 elements, 1.78 mm, f/2.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.78 / 2.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.507, 0.277, (1.5346, 56.16)),  # 1: stop
    (0.594, 0.11, None),
    (0.857, 0.207, (1.5346, 56.16)),
    (1.165, 0.192, None),
    (-1.725, 0.363, (1.5346, 56.16)),  # 5
    (-0.417, 0.02, None),
    (-1.969, 0.223, (1.5346, 56.16)),
    (0.701, 0.15, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.341, None),  # 10
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.9355, 8.224e-01, 5.696e+00, -2.885e+01, 2.376e+02, 0.0, 0.0, 0.0),
    2: (1.82, -8.873e-01, 9.455e+00, -1.696e+02, 1.032e+03, 0.0, 0.0, 0.0),
    3: (-2.673, -6.599e-02, -3.034e-01, -6.686e+01, 3.728e+02, 0.0, 0.0, 0.0),
    4: (4.633, 9.438e-02, -2.144e+00, -2.605e+01, 7.152e+01, -1.369e+02, 0.0, 0.0),
    5: (-4.833, -6.442e-02, 3.103e+00, 5.603e+01, -7.936e+02, 4.579e+03, -1.254e+04, 1.292e+04),
    6: (-4.106, -1.313e+00, 8.23e+00, -1.387e+01, 9.499e+00, 9.565e+01, -3.857e+02, 3.878e+02),
    7: (0.0, -6.242e-01, 2.69e+00, -2.486e+00, -1.369e-01, 1.515e-01, 1.839e+00, -1.218e+00),
    8: (-15.47, -1.07e+00, 2.669e+00, -5.709e+00, 8.121e+00, -7.032e+00, 2.976e+00, -2.847e-01),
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
