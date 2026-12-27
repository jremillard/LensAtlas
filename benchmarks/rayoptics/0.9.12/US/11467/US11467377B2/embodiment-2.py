"""US11467377B2/embodiment-2: miniature camera lens, 4 elements, 1.327 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.327 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (0.618467252, 0.282, (1.535, 56.27)),
    (3.416065403, 0.034, None),
    (0.0, 0.117, None),
    (-1.162407401, 0.266, (1.535, 56.27)),  # 5
    (-0.348828145, 0.059, None),
    (-0.230253772, 0.19, (1.642, 22.46)),
    (-0.335439926, 0.033, None),
    (0.768985307, 0.179, (1.642, 22.46)),
    (0.396082053, 0.101, None),  # 10
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.31, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.1365642, 3.107286e-01, -5.963608e+00, 1.674859e+02, -2.923604e+03, 3.130049e+04, -1.849124e+05, 4.504404e+05),
    3: (-0.7811687, 9.618249e-01, -8.649125e+01, 3.266812e+03, -6.758126e+04, 7.495798e+05, -4.270347e+06, 9.766372e+06),
    5: (-3.065997, -3.912598e+00, 1.503082e+02, -5.174354e+03, 9.841179e+04, -1.114814e+06, 6.869561e+06, -1.778629e+07),
    6: (-6.081871, 2.90221e+00, -9.989074e+01, 1.513108e+03, -1.03589e+04, 4.179823e+04, -1.76561e+05, 4.189037e+05),
    7: (-5.317767, 4.792231e+00, -2.008042e+02, 3.593136e+03, -3.596293e+04, 2.279924e+05, -8.69211e+05, 1.384791e+06),
    8: (-0.8457929, 1.528043e+01, -4.013511e+02, 6.359907e+03, -6.020878e+04, 3.365563e+05, -1.018504e+06, 1.278224e+06),
    9: (-52.91583, 5.854545e-01, -2.569697e+02, 4.337255e+03, -3.674555e+04, 1.741274e+05, -4.409546e+05, 4.633543e+05),
    10: (-8.086603, -4.363494e+00, 6.300384e+00, 1.193294e+02, -8.97028e+02, 2.748052e+03, -4.041443e+03, 2.337879e+03),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
