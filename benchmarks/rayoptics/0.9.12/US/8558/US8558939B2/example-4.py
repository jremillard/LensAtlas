"""US8558939B2/example-4: miniature camera lens, 3 elements, 3.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2  # not given in the patent
EPD = 3.71 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1
    (0.0, -0.22, None),  # 2: stop
    (1.046, 0.64, (1.5802, 56.3)),
    (2.349, 0.55, None),
    (-2.623, 0.5, (1.8047, 24.3)),  # 5
    (-5.254, 0.45, None),
    (3.543, 0.77, (1.5802, 56.3)),
    (2.227, 0.18, None),
    (0.0, 0.15, (1.5139, 60.7)),
    (0.0, 0.18, None),  # 10
    (0.0, 0.5, (1.5204, 52)),
    (0.0, 0.12, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (-0.18419, 3.0273e-02, 7.456e-02, -6.5954e-02, 8.1976e-02, 8.6558e-02, 1.8458e-01, 0.0),
    4: (10.553, -2.4998e-02, -1.38e-01, 3.8914e-01, -6.8935e-01, -2.6705e+00, 4.2813e+00, 0.0),
    5: (-32.944, -3.9851e-01, 1.7092e-01, -7.4197e-01, 1.8564e-01, 2.0367e+00, -2.3722e+00, -1.0792e+01),
    6: (12.434, -1.1677e-01, 7.1559e-02, 3.1016e-03, 2.0201e-02, -1.4425e-02, -1.7903e-02, 2.4104e-02),
    7: (-50.0, -1.7378e-01, 3.9679e-02, 4.436e-03, 1.1508e-03, -1.7953e-04, -3.1225e-04, 3.6588e-05),
    8: (-15.765, -8.5782e-02, 9.6683e-03, -1.4974e-03, 1.3844e-04, -1.8312e-05, -4.1008e-05, 1.0859e-05),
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
