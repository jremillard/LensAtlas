"""US9030750B2/example-6: microscope objective, 9 elements, 10 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    12: (0.0, 4.55967e-08, 3.98721e-11, -1.7441e-13, 3.52316e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (10.034, 2.99, 1.723),  # 1
    (-555.043, 2.99, 1.583),
    (5.441, 2.61, None),
    (-5.779, 6.2, 1.639),
    (38.752, 4.5, 1.603),  # 5
    (-11.53, 0.16, None),
    (55.112, 4.46, 1.498),
    (-12.079, 1.46, 1.795),
    (-21.497, 0.2, None),
    (0.0, 1.5, 1.517),  # 10
    (0.0, 0.2, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 1.5, 1.517),
    (0.0, 0.2, None),  # 15
    (16.598, 3.58, 1.603),
    (-104.559, 0.46, None),
    (14.805, 3.03, 1.652),
    (55.78, 7.57, 1.804),
    (14.879, 4.68, None),  # 20
]


def build(rows, distance=1e10, first=1):  # first: number in the lens
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
        if first + number - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + number - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
out["bf"] = float(lens.bfl)
print(json.dumps(out))
