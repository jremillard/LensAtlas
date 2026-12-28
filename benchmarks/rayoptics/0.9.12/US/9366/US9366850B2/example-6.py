"""US9366850B2/example-6: microscope objective, 9 elements, 10 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, 5.5e-08, -3.45643e-10, 6.04217e-12, -4.24525e-14, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-9.751, 1.0, 1.564),  # 1
    (6.601, 1.8, 1.847),
    (12.767, 3.3, None),
    (-8.351, 1.0, 1.804),
    (80.027, 2.9, 1.548),  # 5
    (-11.035, 0.8, None),
    (0.0, 2.8, 1.517),
    (0.0, 0.1, 1.528),
    (0.0, 0.0, 10001.0),
    (0.0, 0.1, 1.557),  # 10
    (0.0, 2.8, 1.517),
    (0.0, 0.5, None),
    (289.941, 1.0, 1.801),
    (26.174, 4.9, 1.498),
    (-18.895, 0.2, None),  # 15
    (66.292, 4.9, 1.498),
    (-16.78, 1.0, 1.785),
    (-27.256, 0.2, None),
    (29.86, 3.6, 1.713),
    (-82.361, 30.66, None),  # 20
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
out["fg1"] = float(build(ROWS[6:20], first=7).fl_obj)
out["fg2"] = float(build(ROWS[0:6]).fl_obj)
print(json.dumps(out))
