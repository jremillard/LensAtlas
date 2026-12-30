"""US8467137B2/example-5: miniature camera lens, 5 elements, 3.81 mm, f/2.54. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.81 / 2.54

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.779, 0.605, (1.535, 56.2)),
    (-4.255, 0.025, None),
    (5.162, 0.29, (1.614, 25.6)),
    (1.466, 0.36, None),  # 5
    (8.068, 0.46, (1.535, 56.2)),
    (7.62, 0.3, None),
    (-7.26, 0.66, (1.535, 56.2)),
    (-0.849, 0.16, None),
    (-3.179, 0.47, (1.535, 56.2)),  # 10
    (1.242, 0.7, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.324, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-2.253, 2.267e-02, -3.731e-03, -8.286e-02, 0.0, 0.0, 0.0),
    3: (0.0, 8.325e-02, -2.496e-01, 9.927e-02, 0.0, 0.0, 0.0),
    4: (0.0, -3.343e-02, 6.164e-02, -2.495e-01, 2.337e-01, 0.0, 0.0),
    5: (-3.902, -3.845e-02, 3.828e-01, -6.47e-01, 5.49e-01, -1.653e-01, 0.0),
    6: (0.0, -1.472e-01, 5.881e-02, 4.979e-02, -4.81e-02, 1.32e-02, 0.0),
    7: (0.0, -1.657e-01, 4.461e-02, -9.158e-02, 4.907e-02, 4.102e-03, 0.0),
    8: (0.0, -1.068e-01, 1.447e-01, -1.734e-01, 4.856e-02, 5.291e-03, 0.0),
    9: (-3.631, -1.207e-01, 1.977e-01, -1.008e-01, 2.428e-02, -2.405e-03, 0.0),
    10: (0.0, 2.545e-02, -1.127e-04, 0.0, 0.0, 0.0, 0.0),
    11: (-10.11, -8.615e-02, 4.142e-02, -1.612e-02, 3.7e-03, -4.699e-04, 2.528e-05),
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
