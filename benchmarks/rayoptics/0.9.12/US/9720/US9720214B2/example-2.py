"""Zoom lens, 13 elements, 46.014 to 244.134 mm, f/4.501 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d21, d24
    1: (1.8, 24.865, 23.605, 24.954042),
    2: (45.58, 6.912, 15.142, 39.801113),
    3: (75.334, 2.572, 1.995, 55.376989),
}

ASPHERES = {  # surface: K, A4, A6
    15: (0.0, 2.0338e-05, 1.235e-07),
    16: (0.0, 6.6864e-05, 2.195e-07),
}  # fmt: skip


def rows(d5, d9, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (90.536, 3.672, 1.48749),  # 1
        (435.993, 0.178, None),
        (65.725, 1.2, 1.8061),
        (44.55, 5.68, 1.497),
        (380.042, d5, None),  # 5
        (54.211, 0.8, 1.7725),
        (18.068, 6.017, None),
        (21.445, 1.644, 1.75211),
        (32.606, d9, None),
        (0.0, 3.336, None),  # 10
        (-54.944, 0.8, 1.6968),
        (22.4, 0.879, None),
        (21.949, 2.402, 1.75211),
        (40.249, 2.0, None),
        (30.135, 3.192, 1.48749),  # 15
        (-170.768, 6.213, None),
        (-134.554, 0.8, 1.75211),
        (35.616, 3.44, 1.51823),
        (-28.839, 0.4, None),
        (85.792, 3.266, 1.497),  # 20
        (-23.513, d21, None),
        (444.302, 1.681, 1.84666),
        (-51.604, 0.81, 1.6968),
        (21.202, d24, None),  # 24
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
