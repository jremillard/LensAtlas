"""US6999242B2/example-12: camera lens, 7 elements, 1 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.87

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.855, 0.21, (1.80238, 40.8)),  # 1
    (0.83, 0.31, None),
    (1.545, 0.29, (1.84666, 23.9)),
    (4.768, 2.57, None),
    (0.0, 0.11, None),  # 5: stop
    (0.885, 0.43, (1.80238, 40.8)),
    (-5.079, 0.1, (1.698947, 30.1)),
    (0.72, 0.08, None),
    (2.21, 0.09, (1.698947, 30.1)),
    (0.944, 0.31, (1.603112, 60.6)),  # 10
    (-3.065, 0.87, None),
    (2.292, 0.21, (1.518229, 58.9)),
    (144.538, 0.43, None),
    (0.0, 0.44, (1.51633, 64.1)),
    (0.0, 0.288529, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.3, 1.1977e-01, 6.17069e-02, -1.61837e-01, 1.55951e-01, -4.47577e-02),
    6: (-0.069653, -6.61431e-02, -4.49055e-02, -6.81707e-02, -4.05399e-02, 0.0),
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
