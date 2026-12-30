"""Camera lens, 4 elements, 6.414 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.32  # no value depends on it

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10
    6: (-1.0, 0.001491962855, -0.007237656912, -0.0009941735345, 7.791150186e-06, 1.911545861e-05, -9.225005602e-07, 6.230067042e-05, -1.828585194e-05),
    7: (-1.0, 0.003663216868, -0.008818113701, -0.000867738673, -5.663043788e-05, -0.0003414160616, 0.0001507686815, 5.326874284e-05, -1.831932427e-05),
    8: (-4.1504, 0.006287614891, -0.002544350849, 0.002051490772, 8.469673589e-05, 0.0001507536334, -0.000875980669, 0.0004117396011, -5.37857725e-05),
    9: (-6.247, 0.01034331111, -0.01224801932, 0.004466616499, 0.0004606376438, -0.0006732784515, 0.0001196045157, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (9.9999, 2.783, 1.58913),  # 1
    (2.6452, 1.35, None),
    (0.0, 0.608, None),
    (12.31, 5.032, 1.755),
    (-4.9054, 0.55, None),  # 5
    (12.9255, 1.262, 1.6336),
    (3.0611, 0.545, None),
    (5.9524, 2.65, 1.53391),
    (-6.6457, 5.7253, None),
    (0.0, 0.5, 1.5168),  # 10
    (0.0, 0.5, None),
    (0.0, 2e-06, None),  # 12
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
