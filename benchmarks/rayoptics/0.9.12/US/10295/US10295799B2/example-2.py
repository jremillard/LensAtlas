"""US10295799B2/example-2: miniature camera lens, 4 elements, 6.89 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.89 / 1.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (6.2189, 3.0, (1.90366, 31.31)),  # 1
    (0.0, 0.4, None),
    (-6.8992, 0.8, (1.6336, 23.61)),
    (5.1154, 0.3, None),
    (0.0, 0.6784, None),  # 5: stop
    (-4.9519, 2.8119, (1.53114, 55.44)),
    (-4.2607, 0.2, None),
    (3.6119, 1.6, (1.53114, 55.44)),
    (0.0, 0.2, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 3.6947, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05, 0.0, 0.0, 0.0),
    4: (-1.0, 2.301282e-02, -5.349566e-02, 6.2747126e-02, -4.6701208e-02, 1.9487573e-02, -3.9298114e-03, 0.0, 0.0, 0.0),
    6: (-1.0, -1.012933e-02, 3.895073e-03, -6.0750918e-02, 5.2383744e-02, -2.762396e-02, 5.9093593e-03, 0.0, 0.0, 0.0),
    7: (-1.0, -1.1950963e-01, 3.3578462e-02, -1.1159663e-02, 2.0327067e-02, -1.2577927e-02, 2.4106217e-03, 0.0, 0.0, 0.0),
    8: (0.1600226, -8.3331235e-02, -5.2844603e-02, 6.8327295e-02, -2.351166e-02, 1.4193003e-03, 5.2639704e-04, 2.3953478e-05, -2.280526e-05, -4.8311884e-07),
    9: (-370142.96, 2.2410789e-02, -5.9370939e-02, 2.7320217e-02, -5.8523204e-03, 3.9001183e-04, 4.430475e-05, -6.6061917e-06, -4.0295622e-07, 5.1459151e-07),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
print(json.dumps(out))
