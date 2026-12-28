"""US9134520B2/example-7: microscope objective, 12 elements, 4.005 mm, NA 0.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.6045

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    10: (0.0, 2.12762e-08, -6.05843e-14, 1.82066e-16, 1.96429e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-5.751, 0.8, 1.603),  # 1
    (4.45, 1.7, 1.8081),
    (12.687, 12.9, None),
    (-35.143, 1.0, 1.7495),
    (16.966, 6.0, 1.43385),  # 5
    (-7.271, 1.5, 1.62374),
    (-13.584, 0.2, None),
    (46.301, 2.0, 1.603),
    (0.0, 0.2, 1.5276),
    (0.0, 0.0, 10001.0),  # 10
    (0.0, 0.2, 1.5569),
    (0.0, 5.0, 1.5924),
    (-14.002, 1.0, 1.6134),
    (26.714, 5.2, 1.43385),
    (-20.575, 0.2, None),  # 15
    (41.645, 1.2, 1.62374),
    (27.0, 3.5, 1.603),
    (-86.481, 0.2, None),
    (17.238, 3.0, 1.7725),
    (57.3, 17.83, None),  # 20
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
out["fg1"] = float(build(ROWS[15:20], first=16).fl_obj)
out["fg2"] = float(build(ROWS[3:15], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
