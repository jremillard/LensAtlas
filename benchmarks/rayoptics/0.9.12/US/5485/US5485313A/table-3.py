"""Zoom lens for an instant camera, 75-125 mm, F/10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d6, d8
    1: (27.902, 0.191, 95.3778),
    2: (14.133, 4.518, 95.3769),
    3: (1.93, 10.912, 95.3809),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 5.9157e-06, -6.0045e-09, 4.9235e-12, 3.0532e-15, -3.1568e-18, -1.0484e-20),
    3: (-1.0, -4.9716e-06, -3.5214e-08, -1.1278e-10, 4.2662e-13, 2.285e-15, -1.5653e-17),
    6: (0.0, 2.2366e-05, -2.0536e-07, 2.4019e-09, -4.5486e-12, -1.8443e-13, 1.0407e-15),
}  # fmt: skip


def rows(d2, d6, d8):
    """Surfaces 1 to 8: radius (0 is flat), thickness, index."""
    return [
        (-103.866, 2.265, 1.494),  # 1
        (42.0302, d2, None),
        (23.1953, 6.0, 1.49354),
        (175.1887, 7.42601, None),
        (-197.0454, 6.0, 1.49354),  # 5
        (-24.8371, d6, None),
        (246.3657, 1.12796, 1.769),
        (40.7847, d8, None),  # 8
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
