"""US7215492B2/example-7: four-element imaging lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

L1 = (1.6935, 53.2)
L2 = L4 = (1.583, 30.0)
L3 = (1.5318, 56.0)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A12
    (0.0, 0.1, None),
    (2.752, 0.71, L1, 3.3816, -1.4458e-02, -1.0763e-03, -5.1909e-03, 0, 0),
    (22.735, 0.35, None, 50.0, -6.9258e-03, 3.4087e-03, 0, 0, 0),
    (-11.479, 0.6, L2, -26.69, -9.2511e-02, 2.2094e-02, -8.6029e-03, 0, 0),
    (2.824, 0.27, None, -11.525, 0, 0, 0, 0, 0),
    (9.304, 1.31, L3, 24.225, 0, 0, 0, 0, 0),
    (-2.623, 0.74, None, -0.83746, -3.8641e-02, 1.9575e-02, -4.4289e-03, 4.6856e-04, 8.3522e-05),
    (2.323, 0.93, L4, -3.4968, -8.9869e-02, 2.033e-02, -1.9985e-03, -8.8233e-05, 2.3698e-05),
    (1.474, 1.0, None, -3.6266, -4.8529e-02, 1.0475e-02, -1.4475e-03, 9.9754e-05, -2.601e-06),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.192909, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
# No F-number in the lens table; the pupil does not change any expected value.
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=4.72 / 4)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 1:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()

fod = opm["analysis_results"]["parax_data"].fod
print(json.dumps({"f": fod.efl, "bf": fod.bfl}))
