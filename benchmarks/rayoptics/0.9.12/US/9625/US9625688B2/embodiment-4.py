"""US9625688B2/embodiment-4: camera lens, 10 elements, 34.47 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 34.47 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (156.683, 2.0, (1.48749, 70.2)),  # 1
    (39.154, 3.56, None),
    (75.419, 4.65, (1.7725, 49.6)),
    (-24596.307, 10.41, None),
    (-220.72, 1.5, (1.58144, 40.8)),  # 5
    (19.974, 7.76, None),
    (32.644, 4.39, (1.883, 40.8)),
    (-112.408, 4.77, None),
    (-61.668, 3.78, (1.883, 40.8)),
    (-20.465, 1.0, (1.62004, 36.3)),  # 10
    (114.664, 2.62, None),
    (0.0, 2.52, None),  # 12: stop
    (74.645, 2.15, (1.72916, 54.7)),
    (-129.232, 5.32, None),
    (-16.296, 0.95, (1.738, 32.3)),  # 15
    (-293.682, 5.27, (1.59522, 67.7)),
    (-20.362, 0.2, None),
    (-67.364, 3.35, (1.58313, 59.4)),
    (-22.066, 38.292492, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    18: (0.0, -1.61559e-05, 3.7481e-09, -5.07547e-11),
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
