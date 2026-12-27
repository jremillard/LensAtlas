"""US10310223B2/embodiment-6: miniature camera lens, 6 elements, 8.58 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.58 / 2.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.099, 1.069, (1.53, 55.8)),  # 1
    (-15.536, -0.055, None),
    (0.0, 0.292, None),  # 3: stop
    (10.406, 0.33, (1.614, 25.6)),
    (27.933, 0.16, None),  # 5
    (7.764, 0.33, (1.639, 23.3)),
    (2.079, 2.3, None),
    (6.387, 1.2, (1.584, 28.2)),
    (5.131, 0.197, None),
    (1.874, 0.446, (1.53, 55.8)),  # 10
    (3.034, 0.986, None),
    (-8.322, 0.686, (1.535, 56.3)),
    (12.687, 0.5, None),
    (0.0, 0.25, (1.517, 64.2)),
    (0.0, 0.504, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.045413, 2.4096e-05, -3.0386e-04, 1.2119e-04, -2.0872e-05, 6.0428e-06, 0.0, 0.0),
    2: (25.284, -6.0473e-03, 5.7351e-03, -1.7062e-03, 3.0941e-04, -2.495e-05, 0.0, 0.0),
    4: (-28.352, -1.7493e-02, 1.6078e-02, -8.2424e-03, 2.3593e-03, -4.504e-04, 3.7254e-05, 0.0),
    5: (-18.991, 3.4978e-02, -8.7681e-03, 7.8642e-04, -1.2627e-03, 3.8988e-04, -3.4714e-05, 0.0),
    6: (14.151, 2.3174e-02, -1.9431e-02, 8.6129e-03, -3.7045e-03, 8.8565e-04, -8.7489e-05, 0.0),
    7: (-0.77307, -2.1146e-02, 3.571e-03, 3.903e-04, -4.5292e-05, 6.036e-06, 0.0, 0.0),
    8: (5.1123, -8.6759e-04, 2.0772e-03, -4.9263e-04, 8.129e-05, -6.4926e-06, 0.0, 0.0),
    9: (-90.0, -4.1392e-02, 3.7114e-02, -1.5954e-02, 4.5916e-03, -7.8931e-04, 7.4246e-05, -2.8043e-06),
    10: (-7.6307, -5.4481e-02, 3.4126e-02, -1.1605e-02, 2.2238e-03, -2.3688e-04, 1.2029e-05, -1.8699e-07),
    11: (-12.795, -2.9021e-02, 1.499e-02, -2.2885e-03, -2.8294e-04, 1.4003e-04, -1.7144e-05, 6.0698e-07),
    12: (7.3461, -5.1365e-02, 3.0128e-02, -6.9258e-03, 9.4152e-04, -7.2246e-05, 2.7857e-06, -6.5799e-08),
    13: (-90.0, -3.7644e-02, 1.6897e-02, -3.4739e-03, 4.0721e-04, -3.1173e-05, 2.0688e-06, -9.6355e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
