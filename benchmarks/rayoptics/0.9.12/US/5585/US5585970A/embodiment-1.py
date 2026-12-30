"""Zoom lens, 14 elements, 24.7 to 117.002 mm, f/3.63 to 5.74. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d13, d19, d24
    1: (32.4458, 1.0, 13.8542, 38.100053),
    2: (11.2472, 9.7032, 7.4402, 53.796989),
    3: (1.0, 25.3695, 1.0, 96.032997),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -1.019e-05, -7.017e-09, 7.76e-12, -1.534e-14),
    21: (0.0, 8.64e-06, 2.559e-08, -5.444e-11, -6.038e-14),
}  # fmt: skip


def rows(d5, d13, d19, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (-131.6912, 2.0, 1.67),  # 1
        (28.0231, 1.5, None),
        (41.1438, 7.9, 1.80518),
        (-760.3533, 2.0, 1.72916),
        (35.4254, d5, None),  # 5
        (40.5115, 1.3, 1.84666),
        (25.2255, 6.5, 1.48749),
        (-65.286, 0.1, None),
        (32.9756, 7.0, 1.48749),
        (-45.4583, 1.3, 1.8061),  # 10
        (325.9241, 0.1, None),
        (40.038, 5.0, 1.60562),
        (-511.1512, d13, None),
        (0.0, 1.5, None),
        (-117.9745, 3.0, 1.84666),  # 15
        (-24.5271, 1.1, 1.5168),
        (37.525, 2.5, None),
        (-26.7507, 1.1, 1.8475),
        (-289.2668, d19, None),
        (90.24, 5.5, 1.6516),  # 20
        (-30.494, 0.1, None),
        (54.2164, 6.0, 1.48749),
        (-51.8277, 1.2, 1.80518),
        (341.9931, d24, None),  # 24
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
print(json.dumps(out))
