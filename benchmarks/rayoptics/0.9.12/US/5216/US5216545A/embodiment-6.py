"""US5216545A/embodiment-6: microscope objective, 6 elements, 8.158 mm, NA 0.46. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.50536

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, -0.00028884, 2.0573e-05, -1.2161e-06, 3.4861e-08),
    3: (0.0, 4.7626e-06, 5.1012e-06, -1.101e-07, 2.3598e-09),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.7811, 1.31, 1.65128),  # 1
    (25.4687, 2.7, 1.7725),
    (-7.7746, 15.4091, None),
    (13.5923, 3.2, 1.56873),
    (-12.2735, 1.02, 1.74),  # 5
    (-27.8541, 0.1, None),
    (8.0421, 2.32, 1.816),
    (89.5093, 5.1732, 1.7847),
    (4.9786, 1.895, None),
    (0.0, -0.29618, None),  # 10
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
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
