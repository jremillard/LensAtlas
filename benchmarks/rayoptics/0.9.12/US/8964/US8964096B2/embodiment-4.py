"""US8964096B2/embodiment-4: camera lens, 8 elements, 51.5 mm, f/1.44. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 51.5 / 1.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (49.765, 5.861, (1.834807, 42.7)),  # 1
    (260.12, 0.1, None),
    (25.471, 4.5, (1.90366, 35.5)),
    (39.023, 1.8, None),
    (57.837, 1.6, (1.761818, 40.1)),  # 5
    (17.263, 9.774, None),
    (0.0, 7.652, None),  # 7: stop
    (-21.469, 1.8, (1.84666, 23.7)),
    (127.101, 6.0, (1.83481, 42.7)),
    (-33.598, 0.2, None),  # 10
    (891.958, 4.5, (1.910822, 35.2)),
    (-76.92, 0.5, None),
    (-131.2, 5.0, (1.910822, 35.2)),
    (-31.165, 1.5, (1.786651, 25.6)),
    (-40.607, 37.805482, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -5.25e-07, 0.0, 0.0, 0.0),
    12: (0.0, 2.47e-06, -2.4e-09, 1.92e-11, -4.33e-14),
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
