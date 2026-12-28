"""US9134520B2/example-10: microscope objective, 10 elements, 10.03 mm, NA 0.75. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 15.045

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    7: (0.0, 1.6667e-08, -3.83938e-14, 1.86752e-16, 6.20047e-19, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-13.348, 1.15, 1.51742),  # 1
    (41.588, 4.6, 1.71736),
    (-24.623, 14.8, None),
    (-166.877, 1.2, 1.7552),
    (26.099, 3.8, 1.603),  # 5
    (0.0, 0.2, 1.5276),
    (0.0, 0.0, 10001.0),
    (0.0, 0.2, 1.5569),
    (0.0, 4.0, 1.5168),
    (-57.175, 0.15, None),  # 10
    (24.188, 7.65, 1.49782),
    (-17.138, 1.5, 1.6134),
    (21.131, 5.3, 1.49782),
    (-93.917, 0.15, None),
    (15.368, 5.4, 1.49782),  # 15
    (494.981, 0.15, None),
    (8.542, 10.0, 1.72916),
    (5.203, 1.426, None),
    (0.0, 0.17, 1.52216),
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
out["fg1"] = float(build(ROWS[10:18], first=11).fl_obj)
out["fg2"] = float(build(ROWS[3:10], first=4).fl_obj)
out["fg3"] = float(build(ROWS[0:3]).fl_obj)
print(json.dumps(out))
