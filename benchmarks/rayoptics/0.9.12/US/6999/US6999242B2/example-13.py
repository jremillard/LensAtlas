"""US6999242B2/example-13: camera lens, 7 elements, 1 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.86

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.686, 0.21, (1.80238, 40.8)),  # 1
    (0.838, 0.31, None),
    (1.532, 0.29, (1.84666, 23.9)),
    (4.456, 2.6, None),
    (0.0, 0.11, None),  # 5: stop
    (0.884, 0.44, (1.7433, 49.3)),
    (-3.817, 0.1, (1.60342, 38)),
    (0.715, 0.09, None),
    (2.243, 0.09, (1.698947, 30.1)),
    (0.828, 0.31, (1.603112, 60.6)),  # 10
    (-3.729, 0.77, None),
    (2.648, 0.21, (1.603112, 60.6)),
    (44.247, 0.43, None),
    (0.0, 0.44, (1.51633, 64.1)),
    (0.0, 0.339516, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.3, 1.1888e-01, 8.30828e-02, -2.46182e-01, 3.32011e-01, -1.68932e-01),
    6: (-0.0946702, -7.14402e-02, -3.93806e-02, -9.10926e-02, -4.05399e-02, 0.0),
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
