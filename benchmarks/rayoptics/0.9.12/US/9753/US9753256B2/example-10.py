"""US9753256B2/example-10: camera lens, 6 elements, 10.23 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 10.23 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (13.5, 1.30006, (1.5891, 61.1)),  # 1
    (5.6904, 1.70676, None),
    (9.4726, 2.50004, (1.5154, 60.8)),
    (-19.2557, 0.20001, None),
    (6.2584, 2.64972, (1.883, 40.8)),  # 5
    (15.1671, 0.62167, None),
    (0.0, 0.30029, None),  # 7: stop
    (-104.8557, 0.7002, (1.9229, 18.9)),
    (4.9025, 1.00333, None),
    (-13.0052, 2.50732, (1.816, 46.6)),  # 10
    (-7.2984, 0.2001, None),
    (7.6082, 2.3, (1.618, 63.3)),
    (-208.1164, 5.40622, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    3: (-1.7376609, -1.7902978e-03, 1.7131125e-03, -5.9608603e-04, -3.0012262e-04, 4.6972344e-04, -2.2700314e-04, 4.9658469e-05, -4.2290159e-06),
    4: (-3.6077879, -5.9373974e-04, -2.6101005e-05, -9.0765188e-04, 1.0880323e-03, -6.2474546e-04, 1.771281e-04, -2.4032274e-05, 1.123569e-06),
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
