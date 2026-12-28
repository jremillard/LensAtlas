"""US9519121B2/example-2: five-element wide-angle lens with odd aspheres. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618
EPD = 1.432 / 2.39
HALF_FIELD = 107.5

L1 = (1.7725, 49.6)
L2 = L5 = (1.53391, 55.89)
L3 = L4 = (1.61399, 25.53)

ROWS = [  # radius (0 is flat), thickness, glass, then K and A4 to A8, odd terms included
    (8.45367, 0.82253, L1),
    (2.6, 1.3645, None),
    (-28.48387, 0.74546, L2, -1.0, -1.8693147e-02, -6.5625976e-03, -3.1144713e-03, 2.7267752e-03, 4.9089476e-04),
    (0.80053, 0.50001, None, -1.0, 7.7369539e-02, -4.9394191e-02, -5.8130538e-02, 8.0531925e-02, -1.2329856e-02),
    (1.11787, 1.12792, L3, -1.0, 9.3204448e-03, 6.5227146e-02, -3.0858975e-02, 4.8740497e-03, 3.2680061e-02),
    (11.03378, 0.14697, None, -1.0, -1.5671249e-01, -1.024646e-02, 1.9606116e-01, 5.1186714e-02, -1.106153e-01),
    (0.0, 0.06055, None),
    (2.04821, 0.29999, L4, -1.0, -2.4892946e-01, -8.7580422e-02, -4.0598764e-02, 1.0092485e+00, -1.2587601e+00),
    (0.75, 1.79999, L5, -2.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    (-1.79076, 1.77071, None, -1.0, -2.5530602e-02, 1.1112599e-02, 2.2834545e-02, -9.9586217e-03, -1.4550151e-02),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.04857, None),
]  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for i, (radius, thickness, glass, *shape) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if i == 7:
        sm.set_stop()
    if shape:
        conic, *terms = shape
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()

print(json.dumps({"f": opm["analysis_results"]["parax_data"].fod.efl}))
