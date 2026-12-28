"""US7848027B2/example-1: microscope objective, 11 elements, 4 mm, NA 0.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 3.84615e-08, 6.10986e-12, -4.20109e-14, 4.07645e-16, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-6.382, 0.99, 1.64),  # 1
    (5.937, 1.49, 1.847),
    (24.965, 13.0, None),
    (0.0, 2.0, 1.517),
    (0.0, 0.2, 1.528),  # 5
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 2.0, 1.517),
    (0.0, 2.96, None),
    (-71.692, 0.96, 1.723),  # 10
    (20.925, 3.94, 1.498),
    (-23.853, 0.08, None),
    (45.604, 4.49, 1.498),
    (-13.795, 1.28, 1.613),
    (18.87, 4.53, 1.498),  # 15
    (-41.299, 0.16, None),
    (25.541, 4.0, 1.498),
    (-109.123, 0.11, None),
    (24.548, 1.11, 1.795),
    (16.02, 4.19, 1.498),  # 20
    (-126.51, 0.09, None),
    (11.572, 2.78, 1.903),
    (18.98, 12.1, None),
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
