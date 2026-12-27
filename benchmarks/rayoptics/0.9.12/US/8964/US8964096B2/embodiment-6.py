"""US8964096B2/embodiment-6: camera lens, 8 elements, 50.5 mm, f/1.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 50.5 / 1.43

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (46.219, 5.995, (1.78542, 47.9)),  # 1
    (507.56, 0.5, None),
    (25.36, 4.222, (1.743972, 44.8)),
    (36.253, 2.021, None),
    (62.808, 2.0, (1.620212, 36.3)),  # 5
    (16.916, 9.3, None),
    (0.0, 7.7, None),  # 7: stop
    (-18.8, 2.505, (1.805181, 25.4)),
    (491.055, 6.156, (1.83481, 42.7)),
    (-33.024, 0.5, None),  # 10
    (-249.48, 5.969, (1.744331, 43.9)),
    (-34.996, 0.5, None),
    (96.43, 1.96, (1.70688, 29.8)),
    (49.849, 1.007, None),
    (63.547, 4.857, (1.743972, 44.8)),  # 15
    (-104.53, 33.469179, None),
]

ASPHERES = {  # surface: K, A4, A6
    16: (-1.0, 3.4e-07, -6.46e-10),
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
