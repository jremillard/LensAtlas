"""US8842378B2/example-4: miniature camera lens, 4 elements, 4.654 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.654 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.695, 0.6338, (1.5247, 56.2)),
    (-3.839, 0.08, None),
    (-2.363, 0.3089, (1.585, 29)),
    (-106.518, 1.0497, None),  # 5
    (-1.593, 0.6699, (1.585, 29)),
    (-1.892, 0.05, None),
    (1.358, 0.5015, (1.5247, 56.2)),
    (1.161, 0.7, None),
    (0.0, 0.3, (1.51633, 64.12)),  # 10
    (0.0, 0.9961, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.4198477, 1.181523e-03, -6.495178e-02, 1.363026e-01, -1.374222e-01, 0.0, 0.0, 0.0),
    3: (-12.97813, -4.268352e-02, -4.601343e-02, 7.908415e-02, -9.983359e-02, 0.0, 0.0, 0.0),
    6: (-4.565055, -1.221993e-01, 1.937259e-02, -9.214001e-02, -1.103217e-01, 4.127733e-02, 9.204231e-02, -8.70976e-02),
    7: (-0.01343932, 7.209626e-03, 2.324196e-02, -2.653377e-02, 2.9676e-03, 1.794455e-03, -1.748302e-04, 1.351646e-04),
    8: (-1.949071, -1.509605e-01, 3.938322e-02, -3.884382e-04, -1.294363e-03, -5.706405e-05, 2.970576e-05, -2.176238e-07),
    9: (-2.201525, -1.448507e-01, 3.944284e-02, -3.444687e-03, -5.280442e-04, 4.557904e-05, 1.223691e-05, -1.966983e-06),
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
