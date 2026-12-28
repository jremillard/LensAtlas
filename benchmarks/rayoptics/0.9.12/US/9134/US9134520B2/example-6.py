"""US9134520B2/example-6: microscope objective, 10 elements, 10.076 mm, NA 0.35. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 7.0532

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    9: (0.0, 2.77779e-08, -5.65073e-14, 2.12592e-16, 1.96429e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-11.185, 1.0, 1.72916),  # 1
    (9.4, 2.0, 1.84666),
    (35.297, 12.0, None),
    (-46.452, 1.4, 1.72342),
    (58.825, 3.8, 1.49782),  # 5
    (-20.449, 0.2, None),
    (-316.639, 2.0, 1.5168),
    (0.0, 0.2, 1.5276),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),  # 10
    (0.0, 4.1, 1.49782),
    (-16.131, 1.3, 1.75692),
    (-26.111, 0.2, None),
    (44.046, 1.2, 1.71736),
    (25.699, 4.7, 1.49782),  # 15
    (-46.962, 0.2, None),
    (22.783, 3.0, 1.755),
    (100.0, 25.95, None),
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
out["fg1"] = float(build(ROWS[13:18], first=14).fl_obj)
out["fg2"] = float(build(ROWS[3:13], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
