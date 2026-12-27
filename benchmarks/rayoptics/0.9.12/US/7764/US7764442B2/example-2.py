"""US7764442B2/example-2: miniature camera lens, 4 elements, 4.112 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.112 / 3.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.01, None),  # 1: stop
    (1.981, 0.693, (1.5331, 56.1)),
    (-7.337, 0.035, None),
    (9.16, 0.295, (1.6142, 25.4)),
    (2.146, 1.002, None),  # 5
    (-4.566, 0.724, (1.5331, 56.1)),
    (-1.093, 0.045, None),
    (2.583, 0.471, (1.5331, 56.1)),
    (0.89, 0.6, None),
    (0.0, 0.5, (1.5168, 64.2)),  # 10
    (0.0, 0.795086, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.5678, -1.066e-03, -1.993e-02, 1.232e-02, -9.613e-03, 0.0),
    3: (38.28, -7.022e-03, -1.661e-02, 2.209e-02, -1.118e-03, 0.0),
    4: (14.24, -5.208e-02, -1.465e-04, 7.146e-02, -3.689e-02, 0.0),
    5: (1.474, -5.223e-02, -2.714e-03, 4.349e-02, -2.494e-02, 0.0),
    6: (4.25, 6.035e-02, -4.287e-02, 2.293e-02, -5.782e-03, 8.216e-04),
    7: (-5.335, -2.916e-02, 1.959e-02, -7.748e-03, 4.514e-03, -6.96e-04),
    8: (-7.513, -6.796e-02, 1.552e-02, -2.881e-04, -1.777e-04, 4.634e-06),
    9: (-4.727, -5.05e-02, 1.312e-02, -2.441e-03, 2.923e-04, -1.856e-05),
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
