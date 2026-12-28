"""US6999242B2/example-15: camera lens, 7 elements, 1 mm, f/2.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1 / 2.77

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (11.859, 0.23, (1.80238, 40.7)),  # 1
    (0.886, 0.35, None),
    (1.689, 0.38, (1.84666, 23.9)),
    (5.373, 2.98, None),
    (0.0, 0.12, None),  # 5: stop
    (0.868, 0.4, (1.7433, 49.3)),
    (2.419, 0.11, (1.647689, 33.8)),
    (0.732, 0.12, None),
    (1.89, 0.09, (1.84666, 23.9)),
    (1.093, 0.33, (1.603112, 60.6)),  # 10
    (-3.344, 0.83, None),
    (2.445, 0.27, (1.48749, 70.2)),
    (-37.684, 0.45, None),
    (0.0, 0.46, (1.51633, 64.1)),
    (0.0, 0.384195, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.55665, 1.4761e-01, -2.95829e-02, 3.79213e-02, -5.88716e-02, 3.154797e-02),
    6: (-0.10239, -5.07761e-02, -3.18134e-02, -5.79304e-02, -2.08294e-02, 0.0),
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
