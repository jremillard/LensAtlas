"""US9036274B2/embodiment-9: miniature camera lens, 5 elements, 1.89 mm, f/2.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.89 / 2.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.065, None),  # 1: stop
    (1.057, 0.277, (1.514, 56.8)),
    (3.165, 0.102, None),
    (-40.883, 0.22, (1.614, 25.6)),
    (2.261, 0.064, None),  # 5
    (3.203, 0.382, (1.535, 56.3)),
    (-1.03, 0.199, None),
    (-0.485, 0.24, (1.614, 25.6)),
    (-0.622, 0.03, None),
    (0.586, 0.24, (1.53, 55.8)),  # 10
    (0.473, 0.4, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.343, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.13182, 4.2012e-02, 5.1113e-01, -1.8422e+00, 2.7855e+00, -9.8802e+00, -1.161e+01, 3.7031e+00),
    3: (-25.381, -3.5972e-02, 2.7515e-02, 9.4271e-01, -4.2968e+00, 7.0708e+00, 1.6109e+00, 0.0),
    4: (-19.405, -7.8978e-01, 8.8031e-02, 1.6001e+00, -7.5918e+00, -3.3849e+00, -2.3903e+00, 0.0),
    5: (-20.441, -8.4489e-01, 1.9961e-01, -6.2181e-01, -1.6848e+00, -3.1747e+00, 2.4239e+00, 0.0),
    6: (-71.686, -3.9244e-01, -7.284e-01, -2.9056e-01, 8.4784e-01, 9.1783e-01, -1.7672e+00, 0.0),
    7: (-0.24659, -1.2426e-01, 4.9261e-01, -7.1571e-01, 9.5381e-01, 3.4176e+00, 1.2041e+00, 0.0),
    8: (-3.048, -3.337e-01, -4.8564e-01, 1.8523e+00, -8.7791e-01, 2.0027e+00, 2.5977e+00, -4.7001e+00),
    9: (-0.86551, 6.4475e-01, -8.4627e-01, 3.4763e-01, 7.8004e-01, 2.3063e-01, -1.0771e-01, 2.5044e-01),
    10: (-6.2122, -4.8907e-01, 1.1022e-01, -1.2076e-01, -7.8298e-03, 1.0663e-01, 1.611e-01, 0.0),
    11: (-4.25, -3.0487e-01, 1.3834e-01, -6.7214e-02, 5.7047e-03, 3.1044e-03, 3.5523e-04, -1.2647e-01),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
