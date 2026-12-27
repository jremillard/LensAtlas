"""US8988793B2/example-1: miniature camera lens, 5 elements, 3.981 mm, f/2.31. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.981 / 2.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.637, 0.6, (1.5346, 56)),  # 1: stop
    (-32.616, 0.05, None),
    (6.151, 0.32, (1.6142, 26)),
    (1.956, 0.393, None),
    (11.05, 0.436, (1.5346, 56)),  # 5
    (577.451, 0.368, None),
    (-15.454, 0.4, (1.6142, 26)),
    (-18.961, 0.157, None),
    (1.508, 0.696, (1.5346, 56)),
    (1.256, 0.235, None),  # 10
    (0.0, 0.3, (1.5163, 64.12)),
    (0.0, 0.767, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.872e-03, -1.595e-03, 2.064e-02, -2.88e-02, 0.0, 0.0, 0.0),
    2: (0.0, -7.666e-02, 2.609e-01, -3.765e-01, 1.617e-01, 0.0, 0.0, 0.0),
    3: (0.0, -1.611e-01, 4.112e-01, -6.07e-01, 3.079e-01, 0.0, 0.0, 0.0),
    4: (0.0, -9.785e-02, 2.488e-01, -3.216e-01, 1.681e-01, 0.0, 0.0, 0.0),
    5: (0.0, -1.15e-01, 1.621e-01, -9.68e-02, 2.778e-02, 0.0, 0.0, 0.0),
    6: (0.0, -1.711e-01, 2.129e-01, -2.767e-01, 2.476e-01, -1.092e-01, 1.524e-02, 3.922e-03),
    7: (0.0, 1.025e-01, -1.608e-01, 8.611e-02, -2.751e-02, -4.373e-03, 1.437e-03, 2.803e-05),
    8: (0.0, -3.79e-02, 6.322e-02, -4.773e-02, 1.355e-02, -3.741e-03, 1.293e-03, -1.694e-04),
    9: (-3.022, -3.313e-01, 1.694e-01, -4.558e-02, 1.782e-03, 9.158e-04, 1.85e-04, -5.656e-05),
    10: (-3.401, -1.661e-01, 7.946e-02, -3.006e-02, 7.85e-03, -1.649e-03, 2.468e-04, -1.788e-05),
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
