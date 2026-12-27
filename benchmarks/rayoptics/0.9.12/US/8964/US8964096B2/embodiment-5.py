"""US8964096B2/embodiment-5: camera lens, 8 elements, 48.6 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 48.6 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (75.255, 6.852, (1.7725, 49.6)),  # 1
    (1172.735, 0.2, None),
    (31.831, 5.0, (1.910822, 35.2)),
    (42.789, 2.348, None),
    (82.956, 1.3, (1.62004, 36.3)),  # 5
    (21.75, 14.256, None),
    (0.0, 7.0, None),  # 7: stop
    (-22.334, 3.213, (1.761818, 26.6)),
    (500.0, 5.816, (1.834805, 42.7)),
    (-35.431, 0.1, None),  # 10
    (45.958, 7.831, (1.834805, 42.7)),
    (-48.332, 1.924, (1.62588, 35.7)),
    (34.937, 2.179, None),
    (80.52, 5.428, (1.8042, 46.5)),
    (-58.021, 37.023877, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 3.06e-06, -2.98e-10, 3.34e-12, 3.01e-15),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
