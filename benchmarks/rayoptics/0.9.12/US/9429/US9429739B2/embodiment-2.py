"""US9429739B2/embodiment-2: camera lens, 6 elements, 2.036 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.036 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.339, 2.2, (1.7725, 51.6)),  # 1: stop
    (3.2, 3.191, None),
    (74.576, 0.8, (1.535, 54.71)),
    (2.597, 1.16, None),
    (9.622, 2.0, (1.6142, 29.58)),  # 5
    (-6.159, 1.489, None),
    (0.0, 1.1, None),
    (0.0, 1.09, None),
    (41.09, 1.345, (1.5913, 63.14)),
    (-4.32, 0.1, None),  # 10
    (9.71, 0.55, (1.9429, 17.9)),
    (4.583, 3.76, (1.4388, 90.95)),
    (-5.664, 2.1, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 1.285, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-1.482909622, -2.60575e-03, -7.4802228e-04, 1.7268449e-05, -4.4051336e-06),
    5: (-1.0, -2.676009e-04, -4.1678164e-04, 7.1327382e-05, -4.81105e-06),
    9: (-1.0, -5.077612e-03, 1.2955517e-03, -4.4681899e-04, 5.8194312e-05),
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
