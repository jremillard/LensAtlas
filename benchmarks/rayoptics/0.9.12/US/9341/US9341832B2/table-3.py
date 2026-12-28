"""US9341832B2/table-3: microscope objective, 10 elements, 4 mm, NA 0.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.4

ASPHERES = {  # surface: K, A2, A4, A6, A8, A10
    7: (0.0, 5.9524e-08, -3.8419e-10, 4.8802e-12, -6.5871e-15, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-8.27, 1.25, 1.517),  # 1
    (9.076, 2.7, 1.717),
    (-12.651, 1.7, 1.652),
    (67.221, 16.1, None),
    (0.0, 3.0, 1.517),  # 5
    (0.0, 0.06, 1.557),
    (0.0, 0.0, 10001.0),
    (0.0, 0.06, 1.528),
    (0.0, 2.5, 1.517),
    (0.0, 3.0, None),  # 10
    (32.895, 5.6, 1.498),
    (-9.973, 1.2, 1.738),
    (17.9, 5.35, 1.64),
    (-30.992, 0.2, None),
    (16.869, 8.0, 1.498),  # 15
    (-12.61, 1.1, 1.517),
    (-85.133, 0.2, None),
    (12.9, 4.0, 1.603),
    (47.354, 0.2, None),
    (5.421, 4.0, 1.903),  # 20
    (4.22, 3.38, None),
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
out["fg1"] = float(build(ROWS[14:21], first=15).fl_obj)
out["fg2"] = float(build(ROWS[4:14], first=5).fl_obj)
out["fg3"] = float(build(ROWS[0:4]).fl_obj)
print(json.dumps(out))
