"""US9507127B2/example-22: camera lens, 7 elements, 4.85 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 4.85 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (23.0056, 0.9, (1.5891, 61.1)),  # 1
    (3.8724, 2.8, None),
    (-32.4747, 3.4999, (1.9037, 31.3)),
    (-13.0377, 0.3, None),
    (15.2776, 2.0022, (1.5316, 55.5)),  # 5
    (-11.8624, 0.2, None),
    (0.0, 0.7499, None),  # 7: stop
    (-6.2056, 1.0, (1.6335, 23.6)),
    (-243.0813, 0.6, None),
    (-89.4026, 2.9956, (1.5316, 55.5)),  # 10
    (-6.9442, 0.1072, None),
    (6.3243, 4.1895, (1.618, 63.3)),
    (-8.5495, 0.88, None),
    (-5.1841, 0.8502, (1.6335, 23.6)),
    (0.0, 0.7, None),  # 15
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 2.90998, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A11
    5: (-0.21183375, -4.874231e-04, 1.2069361e-05, -3.8428797e-06, -5.5627137e-08, 2.4689284e-09, 1.434999e-09, 6.9510273e-10, -5.0970771e-11, -5.1632835e-13),
    6: (-0.37815412, -1.5996449e-04, -8.6173667e-05, -3.1984517e-06, 3.9299487e-07, 8.869687e-08, 8.3338978e-09, -1.649726e-09, -7.3667181e-11, 9.6115209e-12),
    8: (-1.0074919459, 5.5610017e-03, -3.6020997e-04, 6.5700553e-06, 1.3203187e-06, 8.8854337e-08, -2.3114873e-08, -1.161116e-09, 4.7095185e-10, -4.2274144e-11),
    9: (-1.0, 6.6659897e-03, 1.935697e-04, 5.3557531e-06, 3.2220795e-07, -2.5236817e-08, -8.8925179e-09, 1.9563284e-10, -3.2854881e-11, -8.2871324e-12),
    10: (0.0, 1.4181041e-03, 3.5673677e-04, -1.4143995e-05, -2.4534805e-07, -2.3729582e-08, 1.0148868e-09, -3.8662082e-11, 7.7485228e-11, -2.6923963e-12),
    11: (-1.17512133, -7.4840516e-04, -4.4572226e-05, -6.8050491e-07, -6.0544058e-08, -2.8155309e-09, -9.9772403e-10, -4.5553936e-11, -1.510075e-12, 1.3733586e-12),
    14: (-3.2419138, -4.5725144e-03, 2.996678e-05, -1.9093698e-06, -3.2685054e-07, 6.6575677e-08, 2.0113809e-08, -3.072622e-09, 7.6250629e-11, 4.6548611e-12),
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
