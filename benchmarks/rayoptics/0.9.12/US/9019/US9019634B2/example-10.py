"""US9019634B2/example-10: camera lens, 6 elements, 1.05 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.05 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (15.078, 1.0001, (1.7725, 49.6)),  # 1
    (3.5849, 2.41053, None),
    (-8.6418, 1.00002, (1.5339, 55.9)),
    (1.7529, 1.55171, None),
    (-17.3481, 1.30033, (1.6336, 23.6)),  # 5
    (-3.9473, 0.67095, None),
    (0.0, 0.20001, None),  # 7: stop
    (3.2492, 2.00649, (1.755, 52.3)),
    (-3.1835, 0.40414, None),
    (-2.2631, 0.60198, (1.9229, 18.9)),  # 10
    (9.2061, 0.10004, None),
    (2.8017, 1.50009, (1.5339, 55.9)),
    (-1.9654, 0.5, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 1.12508, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    3: (-1.0, 2.264099e-02, 9.8674636e-03, 9.4672569e-04, -3.2037994e-03, 3.0629965e-05, 1.5570189e-04),
    4: (-1.0, 1.0116639e-02, 3.0225304e-02, 2.1775019e-02, 9.0362897e-03, -2.4509923e-03, -6.0958646e-03),
    5: (-1.0, 6.9279135e-03, -4.9059337e-03, 2.6546955e-03, 4.3318198e-03, 1.4690108e-03, -2.8401252e-03),
    6: (-1.0, -2.6611278e-03, 4.0795282e-03, -2.472043e-04, -2.8088451e-04, -1.6063163e-04, -4.260208e-05),
    12: (-1.0, -2.5049753e-02, -5.8822184e-03, 5.5505889e-03, 2.7285266e-03, 3.2719457e-04, 2.9205341e-04),
    13: (-1.0, -5.9254798e-03, 2.9919005e-02, 6.5599273e-04, -4.029506e-03, -2.7386507e-04, 3.5738004e-03),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
print(json.dumps(out))
