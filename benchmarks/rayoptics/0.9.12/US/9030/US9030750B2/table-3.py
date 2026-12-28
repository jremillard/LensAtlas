"""US9030750B2/table-3: microscope objective, 15 elements, 3.33 mm, NA 1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.324

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    13: (0.0, 1.92301e-08, -1.018e-10, 3.71803e-13, 4.33291e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (8.677, 3.3, 1.717),  # 1
    (38.524, 3.9, 1.67),
    (4.601, 2.83, None),
    (-4.373, 7.2, 1.816),
    (53.913, 5.5, 1.62),  # 5
    (-9.179, 0.2, None),
    (-44.159, 1.0, 1.816),
    (24.737, 4.51, 1.498),
    (-20.928, 0.2, None),
    (17.313, 7.71, 1.498),  # 10
    (-14.028, 1.0, 1.816),
    (0.0, 0.2, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.557),
    (0.0, 1.0, 1.517),  # 15
    (0.0, 0.1, None),
    (17.877, 7.8, 1.498),
    (-17.427, 1.0, 1.72),
    (-269.06, 0.1, None),
    (13.988, 8.0, 1.498),  # 20
    (-17.41, 1.01, 1.517),
    (90.644, 0.12, None),
    (6.752, 3.71, 1.652),
    (10.382, 0.12, None),
    (3.538, 3.37, 2.003),  # 25
    (1.261, 0.65, 1.518),
    (0.0, 0.14, 1.515),
    (0.0, 0.17, 1.522),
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
