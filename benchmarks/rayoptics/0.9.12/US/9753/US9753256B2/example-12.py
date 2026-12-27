"""US9753256B2/example-12: camera lens, 6 elements, 9.96 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 9.96 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (9.4616, 1.70006, (1.5891, 61.1)),  # 1
    (5.5765, 1.50002, None),
    (-1600.0989, 2.25002, (1.618, 63.3)),
    (-13.2059, 0.1, None),
    (5.5969, 2.50026, (1.8061, 40.9)),  # 5
    (14.1507, 0.84998, None),
    (0.0, 0.2, None),  # 7: stop
    (893.9375, 0.84997, (1.9229, 18.9)),
    (5.3658, 0.80001, None),
    (-11.6782, 2.89999, (1.883, 40.8)),  # 10
    (-7.2508, 0.10001, None),
    (8.1201, 2.29998, (1.618, 63.3)),
    (-80.0, 5.0, None),
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.35329, None),  # 15
]

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8
    5: (-1.0, -2.2560817e-04, 2.275377e-03, -1.9585518e-03, 1.0995384e-03, -2.8829049e-04, 3.0696346e-05),
    6: (-1.0, 3.4855282e-03, -7.9891535e-03, 7.9992678e-03, -4.0367159e-03, 9.8125289e-04, -8.8533321e-05),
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
