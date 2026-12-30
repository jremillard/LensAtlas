"""Zoom lens, 15 elements, 14.188 to 146.527 mm, f/4.081 to 5.772. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.71  # no value depends on it

POSITIONS = {  # d6, d12, d15, d16, d21, d27
    1: (0.6, 3.029, 11.864, 6.7347, 4.855, 12.817),
    2: (21.034, 2.912, 7.062, 0.8467, 2.146, 34.366),
    3: (43.881, 6.323, 1.172, 0.7987, 1.521, 45.483),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (2957.111, 2.74897e-05, -2.31031e-07, 7.95684e-10, 0.0),
    8: (-0.644, 5.22147e-05, 5.1031e-08, -1.57179e-09, 0.0),
    13: (0.0, 4.88971e-06, -1.14353e-07, 0.0, 0.0),
    14: (0.0, -5.60472e-05, 2.18529e-06, 0.0, 0.0),
    17: (-1.257, 4.80756e-06, -2.60055e-07, 3.00456e-09, -1.02819e-10),
    18: (-2195.35, 5.38982e-06, -2.15912e-07, 3.2875e-09, -1.09911e-10),
    22: (1.755, 1.54149e-05, 3.03258e-07, 1.72256e-09, -2.02999e-12),
    23: (-0.358, 0.000101498, 6.06222e-07, -2.38187e-11, 7.96386e-11),
}  # fmt: skip


def rows(d6, d12, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (72.4565, 2.1, 1.8),  # 1
        (41.1185, 0.3, None),
        (40.9224, 6.1848, 1.497),
        (320.4688, 0.15, None),
        (48.8237, 4.9113, 1.618),  # 5
        (291.729, d6, None),
        (-646.5767, 1.2, 1.8061),
        (13.676, 5.49, None),
        (-36.7175, 0.9, 1.8061),
        (52.4486, 0.15, None),  # 10
        (24.247, 3.5558, 1.80518),
        (-34.2058, d12, None),
        (-17.7415, 1.5854, 1.68893),
        (-10.2856, 0.8532, 1.72916),
        (-1373.0337, d15, None),  # 15
        (0.0, d16, None),
        (24.6873, 2.4399, 1.58913),
        (-368.8963, 0.15, None),
        (30.253, 3.146, 1.618),
        (-23.0699, 0.9, 1.90366),  # 20
        (438.5839, d21, None),
        (23.4072, 9.1342, 1.497),
        (-25.6241, 5.38, None),
        (-34.6912, 4.2304, 1.53172),
        (-15.1642, 1.2, 1.883),  # 25
        (-386.4639, 3.1186, 1.69895),
        (-78.0172, d27, None),
        (0.0, 4.0, 1.51633),
        (0.0, 0.745, None),  # 29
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
out["ih_2"] = None  # this program cannot calculate it
out["ih_3"] = None  # this program cannot calculate it
print(json.dumps(out))
