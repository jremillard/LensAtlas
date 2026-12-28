"""US9632288B2/example-5: camera lens, 6 elements, 4.97 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.97 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.6846, 1.79993, (1.7725, 49.6)),  # 1
    (3.0989, 1.90007, None),
    (15.2582, 2.20002, (1.8061, 40.9)),
    (-31.9108, 0.93962, None),
    (0.0, 0.75008, None),  # 5: stop
    (33.854, 1.16473, (1.9591, 17.5)),
    (9.9867, 0.50176, None),
    (-55.0, 2.59991, (1.883, 40.8)),
    (-6.0861, 0.10724, None),
    (7.269, 4.17639, (1.618, 63.3)),  # 10
    (-8.2021, 0.85007, None),
    (-7.4959, 0.85007, (1.9591, 17.5)),
    (-79.7461, 0.7, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 2.64199, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    3: (0.0, -5.9813455e-05, -2.1204534e-05, -2.5874152e-06, 2.8478921e-07),
    4: (0.0, 3.2449802e-04, 4.7307619e-05, -1.3569078e-06, 6.0244276e-07),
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
