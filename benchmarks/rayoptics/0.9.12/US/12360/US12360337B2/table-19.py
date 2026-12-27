"""US12360337B2/table-19: five-element telephoto lens. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A14
    (4.9438, 2.74, (1.543, 56.1), 0.726959, -2.97968e-04, -2.57643e-05, 1.99468e-06, -4.8512e-07, 2.70247e-08, 0),
    (-24.5287, 0.1, None, 0, 2.3705e-03, -1.2848e-04, -6.19635e-06, 5.18614e-06, -5.65383e-07, 4.57167e-08),
    (8.4967, 0.96, (1.629, 23.3), -19.8449, -3.83414e-03, -8.60239e-05, 1.9066e-05, 9.01807e-07, 1.30677e-07, 0),
    (3.0696, 0.48, None, -3.54294, 2.2751e-03, -6.38411e-04, 1.22916e-04, -5.63116e-06, -7.9638e-07, 2.11335e-07),
    (0.0, 0.27, None),  # stop
    (-6.5485, 1.12, (1.654, 21.3), 0, -6.7793e-05, -9.67318e-05, 0, 0, 0, 0),
    (-5.396, 0.11, None),
    (54.5302, 0.95, (1.522, 48.4), 0, 2.72577e-03, 1.92913e-05, -8.20973e-05, 3.18603e-05, -6.15073e-06, 4.58166e-07),
    (15.6395, 1.1, None, 0, 4.60576e-03, -3.75279e-05, -3.14166e-05, 1.26244e-05, -1.87565e-06, 0),
    (13.0528, 0.8, (1.674, 19), 0, 1.18277e-03, -7.05315e-06, 2.00116e-06, -2.23949e-07, 0, 0),
    (13.5018, 8.57, None),
    (0.0, 0.21, (1.516, 64.17)),
    (0.0, 1.7, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=19.89 / 4.18)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=10.61, flds=[0.0, 10.61])
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == 5:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
        )
opm.update_model()
print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl}))
