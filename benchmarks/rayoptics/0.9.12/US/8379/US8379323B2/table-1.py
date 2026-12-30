"""Miniature camera lens, 6 elements, 4.35 mm, f/2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-0.595086, 0.019778, 0.0266008, -0.0271006, 0.0303548, -0.0295379, 0.00520952, 0.0),
    3: (-1.0, 0.0176094, 0.0702485, -0.0906988, -0.0703179, 0.119766, -0.0498156, 0.0),
    4: (-3.40839, -0.0784598, 0.162294, -0.192185, 0.0850525, -0.105664, 0.0844373, 0.0),
    5: (-1.0, -0.10228, 0.194798, -0.152184, 0.0404229, 0.0310189, -0.000502264, 0.0),
    6: (3.0, -0.250966, 0.131837, -0.176368, 0.155123, -0.0252004, 0.000249919, 0.0),
    7: (-1.0, -0.281093, 0.176878, -0.133764, 0.0746328, -0.00601139, -0.00536282, 0.0),
    8: (-1.0, -0.105883, 0.0802386, 0.00667582, -0.0209288, 0.00617892, -0.00048916, 0.0),
    9: (-0.63443, -0.0156333, 0.00623103, -0.000110583, 0.00147629, 0.00104199, 0.0, 0.0),
    10: (0.0389386, -0.00767629, -0.00021699, 0.00454114, 0.000850047, 5.64722e-05, -2.29554e-05, 0.0),
    11: (-0.736101, 0.07659, -0.0266978, 0.0340343, -0.0112146, 0.00122347, -1.63845e-05, 0.0),
    12: (-2.90176, 0.0797879, -0.0390276, 0.00791676, -0.000678177, 5.06513e-05, -4.30018e-06, -6.9806e-08),
    13: (-1.0, 0.0440046, -0.0219589, 0.00265336, 4.21335e-05, -2.59321e-05, -2.13623e-06, 5.26659e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.215, None),  # 1
    (1.70559, 0.51, 1.543),
    (-16.9687, 0.084, None),
    (3.7433, 0.304, 1.634),
    (1.59156, 0.523, None),  # 5
    (12.9449, 0.264, 1.634),
    (5.0309, 0.15, None),
    (-11.0995, 0.62, 1.544),
    (-2.23589, 0.2, None),
    (-2.28345, 0.5, 1.544),  # 10
    (-1.225, 0.695, None),
    (-1.13279, 0.365, 1.544),
    (-8.9286, 0.4, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.283, None),  # 15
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
