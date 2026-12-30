"""Camera lens, 4 elements, 2.004 mm, f/2.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.1  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    6: (-0.423314, 0.00134859, -0.00506936, 0.00169123, 0.00170678, -0.00014972, -0.000688557, 0.00019005),
    7: (-0.929601, 0.0895725, -0.0539842, 0.0831992, -0.0531253, 0.0102294, -0.000436706, 0.000287665),
    8: (-1.45933, 0.0238184, -0.00118161, 0.00211442, -0.000808591, 8.70251e-05, 9.13405e-06, 1.822e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.6, 1.5336),  # 1
    (2.585, 1.9323, None),
    (-2.7288, 2.0, 1.84666),
    (-3.2964, 0.2148, None),
    (0.0, 0.395, None),  # 5
    (2.4046, 3.3408, 1.5336),
    (-0.7866, 1.0843, 1.6345),
    (-2.584, 2.1187, None),
    (0.0, 0.3, 1.5168),
    (0.0, 0.1, None),  # 10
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
