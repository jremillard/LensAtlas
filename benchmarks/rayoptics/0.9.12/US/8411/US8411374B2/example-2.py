"""US8411374B2/example-2: miniature camera lens, 5 elements, 4.83 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.83 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.31, None),  # 1: stop
    (2.641, 0.77, (1.53368, 55.9)),
    (-6.951, 0.17, None),
    (11.891, 0.32, (1.6142, 25.59)),
    (2.044, 0.41, None),  # 5
    (6.552, 0.77, (1.53368, 55.9)),
    (-9.219, 0.52, None),
    (-2.586, 0.75, (1.53368, 55.9)),
    (-1.178, 0.57, None),
    (-6.217, 0.56, (1.53368, 55.9)),  # 10
    (2.099, 0.58, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.61, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-0.897, 9.37088e-03, -1.00458e-03, 2.75896e-03, 0.0, 0.0),
    3: (-160.384, 1.74714e-02, -3.14751e-03, 3.62813e-03, 0.0, 0.0),
    4: (34.466, -1.09321e-02, 4.45947e-03, -4.64501e-03, 6.44346e-04, 0.0),
    5: (0.088, -8.74463e-02, 5.0931e-02, -2.36496e-02, 3.95168e-03, 0.0),
    6: (0.0, -3.03462e-02, -3.32371e-03, 4.95235e-03, -2.82618e-04, 0.0),
    7: (0.0, -3.0071e-02, 1.58202e-02, -1.11251e-02, 2.5802e-03, 0.0),
    8: (0.77, -3.12677e-02, 4.48383e-02, -1.24677e-02, 2.40034e-03, -1.87309e-04),
    9: (-1.402, 2.39508e-02, -1.37276e-02, 6.80327e-03, -1.59985e-04, -1.35344e-04),
    10: (5.099, 1.71397e-02, -1.05561e-02, 1.20948e-03, 2.5881e-05, -2.9353e-06),
    11: (-9.742, -1.9408e-02, 2.38798e-03, -6.01021e-04, 7.14531e-05, -3.32052e-06),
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
