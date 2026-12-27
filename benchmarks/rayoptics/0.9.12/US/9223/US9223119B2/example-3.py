"""US9223119B2/example-3: camera lens, 9 elements, 18.21 mm, f/3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 18.21 / 3.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (32.413, 1.3, (1.72, 50.2)),  # 1
    (14.451, 7.36, None),
    (-170.774, 1.0, (1.72, 50.2)),
    (38.022, 0.1, None),
    (21.514, 2.27, (1.92286, 18.9)),  # 5
    (31.158, 32.36, None),
    (30.945, 2.67, (1.7433, 49.3)),
    (1744.885, 2.8, None),
    (19.076, 0.8, (1.84666, 23.9)),
    (11.515, 4.1, (1.60311, 60.6)),  # 10
    (-51.101, 1.8, None),
    (0.0, 2.03, None),  # 12: stop
    (-99.968, 1.8, (1.6779, 54.9)),
    (21.571, 13.76, None),
    (-47.215, 1.2, (1.58306, 30.2)),  # 15
    (-46.684, 0.27, None),
    (21.961, 2.4, (1.58267, 46.4)),
    (50.717, 18.21, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -8.20445e-06, -4.85557e-08, 1.1874e-10, 0.0),
    13: (0.0, -3.29655e-06, 3.35387e-07, -7.73602e-10, 0.0),
    16: (0.0, 3.39745e-05, 2.25152e-07, -1.22872e-09, 7.03392e-12),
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
