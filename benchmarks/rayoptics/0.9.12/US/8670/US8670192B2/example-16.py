"""US8670192B2/example-16: camera lens, 5 elements, 4.48 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.48 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-10.7518, 1.196, (1.58913, 61.1)),  # 1
    (4.0976, 1.9412, None),
    (5.6648, 3.4861, (1.883, 40.8)),
    (-8.5981, 0.1541, None),
    (0.0, 0.7942, None),  # 5: stop
    (-3.2163, 0.7, (1.61396, 25.5)),
    (4.9408, 0.15, None),
    (4.2239, 2.0147, (1.53389, 56)),
    (-5.3496, 0.2, None),
    (4.6585, 1.4002, (1.53389, 56)),  # 10
    (74.9995, 4.0, None),
    (0.0, 0.5, (1.5168, 64.2)),
    (0.0, 0.9343, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A10
    6: (-1.0, 3.2487664e-04, -3.0433278e-04, -2.5044545e-04, 2.8380751e-05, 7.3176261e-05, 4.1173565e-05, -3.2526995e-05, -6.8112242e-06),
    7: (-1.0, -1.3898717e-03, -1.4974243e-03, -1.1883616e-04, 1.2403156e-04, -2.9658062e-05, -1.6553625e-04, 7.7273291e-05, -1.4400348e-05),
    8: (-4.1504, 8.2421994e-04, 3.6466508e-03, 9.4341211e-06, -5.4218695e-05, -1.4943625e-05, 5.3259581e-06, -1.2250389e-05, 6.9794471e-06),
    9: (-6.247, -3.496385e-03, -4.2876187e-04, 6.0405406e-05, 2.6649827e-04, 1.4128441e-05, 7.0641803e-05, 0.0, 0.0),
    10: (-1.0, -4.4122977e-04, 1.5120126e-04, 1.8071005e-05, -3.000574e-05, 1.1206384e-05, 5.0153717e-05, 0.0, 0.0),
    11: (-1.0, 3.6350878e-03, 4.7198832e-05, -3.5361784e-04, -1.920791e-04, 2.0212315e-05, 9.1380311e-05, 0.0, 0.0),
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
