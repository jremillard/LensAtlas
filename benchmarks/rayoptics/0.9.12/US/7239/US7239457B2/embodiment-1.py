"""US7239457B2/embodiment-1: camera lens, 5 elements, 3.88 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.88 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (300.0, 0.8, (1.768, 49.2)),  # 1
    (3.777, 2.9, None),
    (0.0, 6.2, (1.7174, 29.5)),
    (0.0, 0.45, None),
    (11.5, 1.8, (1.7408, 27.8)),  # 5
    (-32.53, 2.5, None),
    (0.0, 0.5, None),  # 7: stop
    (13.88, 3.0, (1.7292, 54.7)),
    (-3.76, 0.75, (1.8052, 25.5)),
    (-20.52, 4.39, None),  # 10
    (41.95, 2.5, (1.5891, 61.3)),
    (-10.0, 1.5, None),
    (0.0, 1.5, (1.5168, 64.2)),
    (0.0, 1.622387, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.76, -2.48e-04, 2.7012e-05, -8.5921e-07, 2.2143e-09),
    12: (0.0, 2.162e-03, -3.3166e-05, 4.5364e-06, -7.5193e-08),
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
