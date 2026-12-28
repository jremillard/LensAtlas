"""US12436362B2/example-7: telephoto lens, 16 elements, 485.248 mm, f/8.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 485.248 / 8.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (121.24923, 1.8, (1.91082, 35.25)),  # 1
    (78.28666, 9.43, (1.64769, 33.79)),
    (-289.02339, 0.5, None),
    (38.28378, 14.492, (1.43875, 94.66)),
    (246.34508, 7.928, None),  # 5
    (164.06147, 1.0, (1.8042, 46.5)),
    (24.44242, 12.54, (1.497, 81.54)),
    (-80.92733, 1.0, (1.90366, 31.34)),
    (176.95895, 35.332, None),
    (0.0, 17.899, None),  # 10: stop
    (66.00793, 2.78, (1.53359, 55.47)),
    (-63.13454, 1.0, (1.65113, 55.89)),
    (-372.45451, 4.412, None),
    (-31.76844, 0.25, (1.59833, 20.31)),
    (-47.20192, 1.0, (1.883, 39.22)),  # 15
    (28.25716, 1.019, None),
    (39.80461, 3.771, (1.62588, 35.74)),
    (-19.42901, 2.0, None),
    (-213.17685, 4.216, (1.64769, 33.82)),
    (-13.26079, 1.0, (1.6779, 54.9)),  # 20
    (24.92319, 3.129, None),
    (30.0204, 2.275, (1.59551, 39.23)),
    (-133.93389, 4.775, None),
    (68.44847, 3.02, (1.59551, 39.23)),
    (-20.86447, 1.0, None),  # 25
    (-20.85168, 1.0, (1.88202, 37.22)),
    (62.02351, 67.563, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.065, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    14: (0.0, -8.8206546e-06, -1.8409472e-08, 1.4159901e-08, 1.0050774e-09, 5.5989696e-11, 9.9807842e-13, -5.7167861e-13, -1.6119275e-13, -1.4036792e-14, 4.5771076e-15, -3.7231498e-17, -9.3243758e-17, 9.952368e-18, -1.707316e-19, -2.9233071e-20, -2.3459313e-21, 2.9645619e-23),
    21: (0.0, -1.0049353e-05, -1.4687945e-07, -4.4333846e-08, 2.0885743e-09, 4.2207661e-10, 7.3422866e-11, 9.6178482e-12, -4.1065094e-12, 2.1192318e-13, -7.1032452e-14, 7.2235632e-15, 1.9024575e-16, -2.2213663e-17, 3.6543837e-18, -3.0021422e-19, -1.6558874e-21, 3.8709612e-23),
    26: (0.0, 1.0403441e-05, -2.9249001e-07, 4.4450908e-08, 8.3726727e-09, 6.9806341e-10, -2.8987344e-11, -3.1117767e-11, -2.9268234e-12, 8.3619775e-13, 9.6122885e-14, -2.1421988e-14, -1.1197836e-15, -6.7394808e-17, -1.1766286e-18, 5.5866148e-20, 3.9325286e-21, 6.1902318e-21),
    27: (0.0, 5.5180875e-06, 6.1674693e-07, -1.1720565e-08, -2.8794138e-09, 1.4226458e-10, 1.3087929e-10, 3.7879211e-11, 4.434428e-12, -1.2760516e-12, -2.0157146e-13, 1.2507055e-14, 5.2195876e-16, 8.6911757e-17, -1.0357945e-17, -4.8578985e-20, -7.2196161e-20, -3.7002064e-20),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 27, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[26:-1])
)
print(json.dumps(out))
