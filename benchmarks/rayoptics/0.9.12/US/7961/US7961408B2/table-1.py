"""US7961408B2/table-1: wide-angle lens, 5 elements, 2.294 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2.294 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.17, 0.7, (1.543, 55.5)),  # 1
    (1.686, 0.54, None),
    (3.733, 0.4, (1.585, 30)),
    (2.268, 0.15, None),
    (9.677, 1.69, (1.697, 55.4)),  # 5: stop
    (-1.9, 0.05, None),
    (4.518, 1.92, (1.697, 55.4)),
    (-2.0, 0.5, (1.847, 23.8)),
    (-27.377, 0.76, None),
    (0.0, 0.3, (1.517, 64.2)),  # 10
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6
    1: (-411.03278, 1.05e-02, 0.0),
    2: (1.36376, -3.758e-02, 0.0),
    3: (-15.66895, -1.3456e-01, 8.5e-04),
    4: (3.66812, -1.6242e-01, -5.56e-03),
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
