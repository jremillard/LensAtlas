"""US8427759B2/example-1: miniature camera lens, 3 elements, 2.778 mm, f/2.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.778 / 2.78

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0101, None),  # 1: stop
    (0.991, 0.4377, (1.5247, 56.2)),
    (11.252, 0.2, None),
    (-1.888, 0.2995, (1.6142, 26)),
    (12.583, 0.43, None),  # 5
    (1.256, 0.6616, (1.5247, 56.2)),
    (2.003, 0.35, None),
    (0.0, 0.3, (1.51633, 64.2)),
    (0.0, 0.5936, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 7.32863e-02, -2.929952e-01, 9.756204e-01, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -1.402649e-01, 8.559119e-01, -1.002302e+00, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -6.915185e-01, 5.621113e+00, -1.574395e+01, 1.659025e+01, -1.707965e+00, 0.0, 0.0),
    5: (0.0, -6.135715e-01, 4.249213e+00, -9.38055e+00, 1.078944e+01, -3.227468e+00, 0.0, 0.0),
    6: (-9.002869, -7.304172e-02, -3.563316e-01, 1.145037e+00, -1.886568e+00, 1.74835e+00, -8.718579e-01, 1.812686e-01),
    7: (-1.563085, -2.460672e-01, 9.489244e-02, -1.609943e-02, -3.619836e-02, 2.63837e-02, -5.759371e-03, -3.783857e-04),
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
