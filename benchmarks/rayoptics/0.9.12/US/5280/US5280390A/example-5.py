"""Zoom lens, 9 elements, 25.89 to 48.7 mm, f/3.9 to 7.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d11, d17
    1: (9.055, 8.636574),
    2: (1.966, 37.095003),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -3.1941806e-05, 1.0516664e-07, -3.0873586e-09),
    11: (0.0, 5.1933004e-05, 8.5697682e-07, -9.3661558e-09),
}  # fmt: skip


def rows(d11, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (267.611, 1.4, 1.834),  # 1
        (11.866, 3.593, None),
        (-110.0, 1.7, 1.49176),
        (-71.552, 0.15, None),
        (15.058, 3.155, 1.71736),  # 5
        (122.688, 5.263, None),
        (22.977, 3.703, 1.48749),
        (-9.368, 1.37, 1.84666),
        (-15.225, 2.055, None),
        (-28.531, 1.4, 1.58913),  # 10
        (-19.623, d11, None),
        (-19.123, 2.495, 1.80518),
        (-13.406, 2.978, None),
        (-12.383, 1.35, 1.834),
        (-17.214, 1.757, None),  # 15
        (-12.197, 1.4, 1.834),
        (-44.061, d17, None),  # 17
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
