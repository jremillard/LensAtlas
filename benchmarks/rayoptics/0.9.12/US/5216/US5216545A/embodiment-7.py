"""US5216545A/embodiment-7: microscope objective, 4 elements, 1.922 mm, NA 1.234. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 4.7435

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 0.0040712, 0.00076758, -0.00016146, 1.7238e-05),
    4: (0.0, -0.0053103, -0.00144, 0.00026935, -4.411e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (4.322, 2.15, 1.497),  # 1
    (-3.0602, 1.41, 1.74),
    (347.1101, 2.3251, None),
    (2.705, 1.53, 1.6425),
    (-10.2978, 0.08, None),  # 5
    (0.8702, 1.0578, 1.51633),
    (0.0, 0.1755, None),
    (0.0, 0.03283, None),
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
