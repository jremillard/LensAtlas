"""Zoom lens, 11 elements, 39.151 to 101.998 mm, f/2.9 to 6.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d15, d21
    1: (1.0002, 15.3002, 7.799),
    2: (13.3102, 1.0, 64.378),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (-100.0, 4.971736374e-05, 9.326790423e-08, 4.473904272e-10, 3.85668185e-12),
}  # fmt: skip


def rows(d4, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (-23.079, 1.24, 1.7552),  # 1
        (-36.946, 0.1, None),
        (-460.172, 2.22, 1.497),
        (-25.636, d4, None),
        (0.0, 4.46, None),  # 5
        (-23.767, 0.8, 1.6228),
        (10.426, 4.6, 1.81474),
        (183.48, 1.07, None),
        (-44.482, 2.33, 1.6779),
        (-163.268, 0.15, None),  # 10
        (129.905, 5.0, 1.618),
        (-25.942, 0.12, None),
        (323.496, 5.18, 1.497),
        (-11.925, 1.08, 1.84666),
        (-18.549, d15, None),  # 15
        (0.0, 2.68, 1.84666),
        (-45.045, 0.12, None),
        (-208.847, 1.4, 1.8042),
        (39.665, 6.8, None),
        (-19.405, 1.5, 1.8042),  # 20
        (-57.51, d21, None),  # 21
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
print(json.dumps(out))
