"""US9134520B2/example-12: microscope objective, 5 elements, 20.015 mm, NA 0.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 10.0075

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    6: (0.0, 4.16667e-08, -1.32746e-13, 2.17799e-16, 1.31199e-18, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-10.14, 2.65, 1.51823),  # 1
    (180.667, 3.3, 1.56883),
    (-13.519, 14.9, None),
    (0.0, 1.5, 1.5168),
    (0.0, 0.2, 1.5276),  # 5
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),
    (0.0, 1.5, 1.5168),
    (0.0, 0.3, None),
    (39.626, 4.5, 1.60311),  # 10
    (-40.984, 0.75, None),
    (15.779, 3.05, 1.603),
    (-36.02, 9.7, 1.80384),
    (20.0, 11.6, None),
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
out["fg1"] = float(build(ROWS[9:14], first=10).fl_obj)
out["fg2"] = float(build(ROWS[3:9], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
