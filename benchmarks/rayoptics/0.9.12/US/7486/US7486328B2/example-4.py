"""US7486328B2/example-4: miniature camera lens, 3 elements, 4.6 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.6 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.166, 0.57, (1.5318, 56)),  # 1
    (3.415, 0.34, None),
    (0.0, 0.67, None),  # 3: stop
    (-0.975, 1.19, (1.5318, 56)),
    (-1.183, 0.1, None),  # 5
    (-14.827, 1.42, (1.583, 30)),
    (4.917, 0.2, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.455468, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.68632, 4.6198e-02, 2.2173e-02, 5.8007e-02, -6.3581e-02, 2.0088e-02),
    2: (0.23185, -8.0039e-03, 1.6438e-02, -6.1975e-02, 3.6836e-02, 0.0),
    4: (0.91535, -9.5458e-02, 3.003e-01, -6.6302e-01, 6.1422e-01, 0.0),
    5: (-3.0283, -1.2399e-01, 5.8553e-02, -3.4044e-02, 1.1351e-02, -2.1894e-03),
    6: (-49.926, 1.6288e-02, -4.2528e-04, -8.3924e-04, 1.868e-04, -1.2872e-05),
    7: (-6.5053, -5.9901e-02, 1.9001e-02, -3.7514e-03, 3.8067e-04, -1.5381e-05),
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
