"""US9329362B2/example-3: camera lens, 11 elements, 23.77 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 23.77 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.84, 1.42, (1.51742, 52.4)),  # 1
    (20.912, 6.55, None),
    (833.382, 1.3, (1.5927, 35.3)),
    (86.332, 8.69, None),
    (32.599, 3.59, (2.00069, 25.5)),  # 5
    (1515.986, 0.15, None),
    (25.975, 5.28, (1.883, 40.8)),
    (-53.99, 2.47, (1.8081, 22.8)),
    (16.687, 0.22, None),
    (17.859, 2.15, (1.713, 53.9)),  # 10
    (25.594, 3.19, None),
    (0.0, 7.0, None),  # 12: stop
    (-9.523, 1.38, (1.8061, 40.7)),
    (-13.158, 0.15, None),
    (133.058, 5.58, (1.883, 40.8)),  # 15
    (-13.512, 1.22, (1.75211, 25.1)),
    (-206.935, 4.32, (1.883, 40.8)),
    (-21.298, 0.9, None),
    (-40.269, 1.2, (1.51742, 52.4)),
    (-268.832, 10.0, None),  # 20
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 3.032219, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-0.891576, 2.2484116e-04, 2.53366e-05, 2.1774318e-04, -1.0404907e-04, 3.0501999e-05, -4.6541104e-06, -1.2296253e-07, 2.2245649e-07, -4.4198888e-08, 2.0652285e-09, 6.0580937e-10, -1.1140225e-10, 5.798845e-12, 2.8469167e-13, -5.911781e-14, 5.0535535e-15, -3.2461844e-16, 1.0459292e-17),
    14: (-0.9211877, 7.952972e-05, 5.1055668e-04, -4.288721e-04, 3.7956223e-04, -1.7049288e-04, 3.5448024e-05, 1.1537504e-06, -2.3009846e-06, 4.2366052e-07, 6.9515088e-09, -1.2405806e-08, 1.3339079e-09, 7.2519906e-11, -2.417434e-11, 1.2073702e-12, 8.9801447e-14, -1.1416432e-14, 3.3888041e-16),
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
