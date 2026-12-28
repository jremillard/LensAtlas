"""US8102607B2/example-1: miniature camera lens, 4 elements, 3.79 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.79 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10, A12, A14, A16
    1: (-0.002373, 0.05306, -0.4735, 2.159, -5.454, 6.947, -3.843, -0.03133),
    2: (98830.0, -0.01526, -0.1014, -0.1728, 0.09344, -0.404, 0.4457, 0.0),
    4: (-1000.0, 0.03056, -0.006841, -0.1207, -0.5793, 1.792, -0.151, 0.0),
    5: (0.2435, 0.1304, -0.5488, 4.486, -14.42, 19.07, 2.331, -13.97),
    6: (-0.1408, -0.8182, 4.452, -24.52, 70.7, -90.18, 0.3682, 66.11),
    7: (0.02819, -0.5554, 1.442, -3.605, 6.169, -5.609, 2.287, -0.1343),
    8: (-0.08585, -0.4115, 0.3714, -0.2949, 0.1714, -0.06389, 0.01301, -0.001087),
    9: (-0.0271, -0.2498, 0.1253, -0.05793, 0.01517, -0.001729, -4.699e-05, 1.355e-05),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.149, 0.614, (1.531, 56)),  # 1
    (206.194, 0.018, None),
    (0.0, 0.025, None),  # 3: stop
    (215.053, 0.322, (1.6142, 26)),
    (2.79, 0.451, None),  # 5
    (-1.141, 0.352, (1.6142, 26)),
    (-1.716, 0.502, None),
    (1.829, 0.806, (1.531, 56)),
    (1.979, 0.092, None),
    (0.0, 0.3, (1.523, 58.6)),  # 10
    (0.0, 0.795, None),
]


def build():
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build()
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
print(json.dumps(out))
