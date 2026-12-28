"""US7848027B2/example-3: microscope objective, 13 elements, 2 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.2

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    7: (0.0, 3.87597e-08, 6.36546e-13, -3.74049e-15, -7.79187e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-4.851, 0.96, 1.624),  # 1
    (3.748, 2.47, 1.755),
    (-4.497, 0.98, 1.744),
    (12.648, 10.95, None),
    (0.0, 2.0, 1.517),  # 5
    (0.0, 0.2, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 2.0, 1.517),
    (0.0, 1.83, None),  # 10
    (-35.41, 0.97, 1.804),
    (16.869, 4.63, 1.498),
    (-17.067, 0.18, None),
    (18.406, 5.5, 1.498),
    (-16.853, 1.48, 1.654),  # 15
    (17.07, 5.47, 1.498),
    (-24.291, 0.2, None),
    (21.356, 6.71, 1.498),
    (-16.671, 1.3, 1.624),
    (78.96, 0.21, None),  # 20
    (19.912, 3.21, 1.498),
    (129.471, 0.16, None),
    (11.278, 2.9, 1.603),
    (20.141, 0.11, None),
    (6.831, 2.78, 1.835),  # 25
    (9.091, 5.62, None),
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
