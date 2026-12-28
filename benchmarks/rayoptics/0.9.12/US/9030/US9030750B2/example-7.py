"""US9030750B2/example-7: microscope objective, 10 elements, 10 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    12: (0.0, 4.61565e-08, 2.28998e-12, -8.36695e-13, 1.0407e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (11.756, 2.54, 1.749),  # 1
    (-38.618, 3.69, 1.581),
    (6.259, 2.7, None),
    (-6.007, 7.0, 1.702),
    (91.996, 4.01, 1.603),  # 5
    (-10.555, 0.2, None),
    (30.007, 4.5, 1.498),
    (-10.51, 1.41, 1.804),
    (-46.511, 0.21, None),
    (25.335, 3.5, 1.617),  # 10
    (0.0, 0.2, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 3.0, 1.617),
    (-25.437, 0.4, None),  # 15
    (11.344, 2.99, 1.62),
    (-1902.674, 7.49, 1.786),
    (15.373, 4.68, None),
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
