"""US9341832B2/example-3: microscope objective, 12 elements, 1.33 mm, NA 0.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.394

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    8: (0.0, 7.3529e-08, -1.2704e-09, 3.6213e-11, -1.4394e-13, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (7.986, 2.2, 1.785),  # 1
    (-6.681, 1.0, 1.734),
    (4.178, 3.0, None),
    (-6.151, 1.7, 1.517),
    (6.151, 12.0, None),  # 5
    (0.0, 3.0, 1.517),
    (0.0, 0.06, 1.557),
    (0.0, 0.0, 10001.0),
    (0.0, 0.06, 1.528),
    (0.0, 2.5, 1.517),  # 10
    (0.0, 0.7, None),
    (89.173, 1.0, 1.804),
    (10.13, 4.7, 1.498),
    (-21.57, 0.15, None),
    (14.331, 6.7, 1.498),  # 15
    (-12.192, 1.0, 1.673),
    (13.3, 5.6, 1.498),
    (-30.758, 0.2, None),
    (19.297, 1.3, 1.569),
    (12.264, 6.2, 1.498),  # 20
    (-27.978, 0.15, None),
    (9.566, 2.9, 1.603),
    (18.2, 0.15, None),
    (5.03, 3.5, 1.804),
    (5.29, 2.95, None),  # 25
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
out["fg1"] = float(build(ROWS[18:25], first=19).fl_obj)
out["fg2"] = float(build(ROWS[5:18], first=6).fl_obj)
out["fg3"] = float(build(ROWS[0:5]).fl_obj)
print(json.dumps(out))
