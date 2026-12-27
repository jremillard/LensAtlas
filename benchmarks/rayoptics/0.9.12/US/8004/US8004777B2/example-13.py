"""US8004777B2/example-13: miniature camera lens, 4 elements, 4.18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 4.18 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.814, 0.811, (1.5305, 55.7)),
    (-4.731, 0.051, None),
    (-65.433, 0.35, (1.583, 30)),
    (1.957, 0.528, None),  # 5
    (-12.634, 0.721, (1.5305, 55.7)),
    (-2.273, 0.889, None),
    (1.649, 0.413, (1.5305, 55.7)),
    (0.917, 0.55, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.404713, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.416787, -4.20004e-03, -1.04883e-02, 3.49395e-03, 5.07477e-03, 0.0),
    3: (-9.68075, 5.38302e-02, 3.28875e-02, -3.64332e-02, 3.05443e-02, 0.0),
    4: (30.0, -2.01285e-02, 5.33428e-02, 1.94122e-02, -1.76511e-02, 0.0),
    5: (-3.90917, -3.16653e-03, 2.55808e-02, 2.25365e-02, -9.17007e-03, 0.0),
    6: (15.547, 8.1975e-03, -4.21175e-03, 1.05535e-02, -8.42634e-03, 2.0734e-03),
    7: (0.0658354, 1.1204e-02, 1.41856e-02, 3.03431e-03, 1.2248e-03, -8.78643e-04),
    8: (-16.4869, -1.5297e-01, 4.81927e-02, -6.40047e-03, 3.88379e-04, -8.60826e-06),
    9: (-5.84554, -7.4157e-02, 1.80952e-02, -3.3514e-03, 3.78695e-04, -1.7994e-05),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
print(json.dumps(out))
