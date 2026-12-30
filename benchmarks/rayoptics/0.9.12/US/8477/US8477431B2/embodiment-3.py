"""Miniature camera lens, 6 elements, 3.8 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.19  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-24.7599, 0.188877, -0.169231, 0.167162, -0.0934924, 0.0498912, -0.0252553),
    2: (-1.0, -0.0282714, 0.0205017, 0.00368193, 0.199669, -0.562962, 0.320589),
    3: (-9.77047, -0.0495761, -0.152095, 0.407387, -1.20493, 1.41232, -0.699005),
    4: (-1.0, -0.121831, -0.152241, 0.339318, -0.613651, 0.454029, -0.116216),
    6: (-1.0, -0.146343, -0.0559075, 0.29009, -0.585972, 0.350501, 0.0),
    7: (40.7728, -0.133106, -0.0247843, 0.0779486, -0.178171, 0.00801383, 0.0),
    8: (-50.0, -0.073225, 0.0503644, -0.195341, 0.268695, -0.222164, 0.0497004),
    9: (0.362201, -0.0357458, 0.000698321, -0.0130825, -0.00760589, 0.0, 0.0),
    10: (0.265246, 0.0463023, 0.00433753, -0.000339695, 0.00176736, 0.0, 0.0),
    11: (-3.42114, -0.139994, 0.154297, -0.134052, 0.0702831, -0.0142688, 0.000822794),
    12: (-1.0, -0.0674725, -0.0163034, 0.00825661, -0.00126954, -8.52798e-06, 9.16729e-05),
    13: (-7.19617, -0.0704709, 0.0230152, -0.00804958, 0.00159891, -0.000179357, 8.32491e-06),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.53366, 0.467, 1.53),  # 1
    (3.9135, 0.142, None),
    (2.4803, 0.334, 1.53),
    (27.2086, 0.01, None),
    (0.0, 0.15, None),  # 5
    (-5.261, 0.25, 1.634),
    (5.8645, 0.154, None),
    (-55.8645, 0.549, 1.544),
    (-1.93977, 0.661, None),
    (-1.53992, 0.491, 1.544),  # 10
    (-0.84086, 0.118, None),
    (-53.8826, 0.619, 1.544),
    (1.0563, 0.7, None),
    (0.0, 0.21, 1.517),
    (0.0, 0.416, None),  # 15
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
