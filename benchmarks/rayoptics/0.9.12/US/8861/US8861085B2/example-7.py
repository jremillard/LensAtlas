"""US8861085B2/example-7: camera lens, 7 elements, 35.48 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 35.48 / 2.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (87.691, 1.5, (1.51633, 64.1)),  # 1
    (18.94, 13.83, None),
    (0.0, 5.38, None),
    (31.052, 12.52, (1.7725, 49.6)),
    (-25.943, 1.49, (1.6398, 34.5)),  # 5
    (-122.37, 1.99, None),
    (0.0, 2.61, None),  # 7: stop
    (226.185, 1.15, (1.7725, 49.6)),
    (79.775, 6.46, None),
    (-16.669, 1.47, (1.69895, 30.1)),  # 10
    (74.368, 4.97, (1.804, 46.6)),
    (-21.842, 0.2, None),
    (-112.086, 2.7, (1.58313, 59.4)),
    (-42.096, 37.76, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, -1.61591e-05, -1.80077e-08),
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
