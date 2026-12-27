"""US10295799B2/example-14: camera lens, 4 elements, 6.42 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 6.42 / 2.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (10.5, 2.6, (1.804, 46.58)),  # 1
    (0.0, 0.4, None),
    (-4.0654, 0.8, (1.6336, 23.61)),
    (5.8796, 0.5531, None),
    (0.0, 0.45, None),  # 5: stop
    (140.1037, 2.3366, (1.53114, 55.44)),
    (-3.5571, 0.2, None),
    (8.4389, 1.8, (1.7725, 49.6)),
    (0.0, 0.1846, None),
    (0.0, 1.0, (1.5168, 64.2)),  # 10
    (0.0, 6.2334, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.2741981e-03, 1.3529127e-03, 1.8968717e-03, -2.9727994e-04, -8.6087094e-05, -1.1924552e-05),
    4: (-1.0, 3.7312088e-02, -1.4068658e-01, 2.788477e-01, -2.7744454e-01, 1.4038229e-01, -2.8019434e-02),
    6: (-1.0, -1.1951082e-02, 4.0934234e-02, -8.3459534e-02, 7.7858836e-02, -3.6132608e-02, 6.7218281e-03),
    7: (-1.0, -6.6417989e-03, 4.8931499e-03, -5.6035212e-03, 7.9882907e-04, 3.4577107e-04, -1.5064765e-04),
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
