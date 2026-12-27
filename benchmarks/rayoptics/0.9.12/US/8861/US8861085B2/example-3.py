"""US8861085B2/example-3: camera lens, 9 elements, 28.27 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28.27 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (83.802, 2.94, (1.51633, 64.1)),  # 1
    (245.595, 0.1, None),
    (42.041, 1.5, (1.6968, 55.5)),
    (20.238, 3.95, None),
    (46.879, 1.5, (1.51633, 64.1)),  # 5
    (15.577, 12.41, None),
    (28.853, 3.27, (1.804, 46.6)),
    (2185.202, 7.67, None),
    (-144.971, 2.3, (1.72916, 54.7)),
    (-30.589, 1.0, None),  # 10
    (0.0, 1.6, None),  # 11: stop
    (517.258, 1.74, (1.64, 60.1)),
    (83.976, 3.13, None),
    (-15.944, 1.63, (1.76182, 26.5)),
    (168.593, 0.25, None),  # 15
    (100.956, 4.39, (1.7725, 49.6)),
    (-23.537, 0.8, None),
    (-72.175, 2.84, (1.58313, 59.4)),
    (-23.348, 37.9, None),
]

ASPHERES = {  # surface: K, A4, A6
    18: (0.0, -2.48914e-05, -2.41786e-09),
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
