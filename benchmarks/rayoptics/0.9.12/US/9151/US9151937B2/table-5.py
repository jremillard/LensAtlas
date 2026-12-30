"""Camera lens, 11 elements, 26.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8
    1: (-9921.522, 0.000599647, -2.35081e-05, -3.20796e-07),
    2: (-3.735, -2.9484e-05, -9.87589e-06, -3.04656e-07),
    3: (-1.357, -0.000707427, 1.47946e-06, 1.15313e-07),
    4: (-2.659, -0.000798462, -2.43747e-05, 5.79988e-07),
    5: (-40.369, 0.00014242, -3.86408e-05, 7.11239e-06),
    6: (-10.478, 0.00117511, -0.000278573, 1.44945e-05),
    7: (-2.268, -0.00011408, -0.00012406, -2.30974e-06),
    8: (-31.531, 0.000420068, 7.16535e-05, -5.41984e-06),
    9: (-8.721, -0.000304856, 1.03002e-05, 0.0),
    10: (-9998.897, -0.000987805, 0.0, 0.0),
    12: (-9998.897, 0.000987805, 0.0, 0.0),
    13: (-8.721, 0.000304856, -1.03002e-05, 0.0),
    14: (-70.427, 0.000169673, -2.70114e-05, 1.08912e-07),
    15: (-9997.91, 0.00171452, 0.000119083, -3.69775e-06),
    16: (-10.478, -0.00117511, 0.000278573, -1.44945e-05),
    17: (-40.369, -0.00014242, 3.86408e-05, -7.11239e-06),
    18: (-2.482, 0.000404572, -8.29704e-05, 0.0),
    19: (-1.068, 0.00263204, -0.000124324, 0.0),
    20: (-2.596, 0.00385952, -0.000123399, 0.0),
    21: (-50.829, 0.000971515, -1.03384e-05, 0.0),
    22: (-5.617, -9.26264e-05, -1.51831e-05, 2.25669e-07),
    23: (-1.0, -0.000400926, -3.90604e-06, -5.44114e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (156.483, 2.97, 1.53368),  # 1
    (-4.185, 0.64, None),
    (5.631, 2.24, 1.6349),
    (2.482, 2.06, None),
    (-12.289, 1.26, 1.53368),  # 5
    (-10.692, 0.3, None),
    (749.711, 0.75, 1.61417),
    (20.875, 0.91, None),
    (9.307, 1.21, 1.53368),
    (-1637.972, 0.05, None),  # 10
    (0.0, 0.05, None),
    (1637.972, 1.21, 1.53368),
    (-9.307, 0.36, None),
    (-16.779, 1.62, 1.61417),
    (-107.079, 0.1, None),  # 15
    (10.692, 1.26, 1.53368),
    (12.289, 2.12, None),
    (-6.33, 2.13, 1.6349),
    (-4.032, 0.2, None),
    (-3.868, 1.91, 1.58366),  # 20
    (11.399, 1.3, None),
    (4.898, 4.02, 1.53368),
    (-20.043, 18.15, None),  # 23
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
