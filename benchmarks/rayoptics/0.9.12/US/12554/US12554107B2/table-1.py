"""US12554107B2/table-1: wide-angle lens, 7 elements, 2.87 mm, f/1.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 2.87 / 1.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (17.846, 1.0, (1.804, 46.57)),  # 1
    (4.601, 4.356, None),
    (-12.548, 0.617, (1.488, 70.42)),
    (4.337, 1.543, None),
    (21.284, 1.634, (1.805, 25.48)),  # 5
    (-21.284, 1.534, None),
    (21.877, 4.106, (1.729, 54.67)),
    (-7.313, 0.071, None),
    (0.0, 0.083, None),  # 9: stop
    (7.686, 2.887, (1.593, 68.53)),  # 10
    (-4.574, 0.697, (1.762, 26.61)),
    (7.218, 1.808, None),
    (7.483, 3.468, (1.554, 71.72)),
    (-7.516, 2.3, None),
    (0.0, 0.4, (1.517, 64.21)),  # 15
    (0.0, 0.945, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    13: (-3.595, 9.017e-05, 4.796e-05, -3.474e-06, 1.942e-07, -3.486e-09),
    14: (-2.602, 3.606e-04, -1.788e-05, 4.611e-06, -2.012e-07, 4.248e-09),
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
