"""Camera lens, 11 elements, 21.072 mm, f/1.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (4.07228, 2.43265e-06, -7.6832e-10, 3.22413e-13, -4.37802e-17),
    18: (-0.889069, -4.1711e-06, 5.93365e-10, -2.9039e-12, 2.55634e-15),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (154.173, 4.0, 1.49171),  # 1
    (48.315, 13.78, None),
    (67.457, 3.2, 1.51633),
    (25.536, 8.28, None),
    (27.833, 3.0, 1.51633),  # 5
    (20.494, 15.9, None),
    (-133.512, 1.8, 1.51633),
    (133.509, 1.26, None),
    (42.447, 5.85, 1.84666),
    (-209.136, 7.5, None),  # 10
    (-66.939, 3.7, 1.834),
    (-37.683, 7.91, None),
    (-25.087, 2.2, 1.84666),
    (34.968, 14.3, 1.6968),
    (-34.971, 6.84, None),  # 15
    (54.229, 15.8, 1.60311),
    (-102.193, 9.64, None),
    (67.149, 13.5, 1.49171),
    (-54.806, 3.53, None),
    (-38.859, 3.2, 1.51633),  # 20
    (-82.721, 0.2, None),
    (0.0, 4.9, 1.49),
    (0.0, 16.254501, None),  # 23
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
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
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
