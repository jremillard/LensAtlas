"""Zoom lens, 10 elements, 3 to 36 mm, f/1.81 to 2.79. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.15  # no value depends on it

POSITIONS = {  # d5, d10, d11, d16, d18, d23
    1: (0.6, 10.303, 7.833, 0.8, 1.729, 1.269943),
    2: (7.816, 4.21, 1.733, 1.591, 7.039, 1.269322),
    3: (25.382, 1.8, 1.5, 3.055, 5.807, 1.270228),
}

ASPHERES = {  # surface: K, A4, A6
    12: (0.0, -0.00022878, -3.2297e-06),
    17: (0.0, -0.00053914, -1.8169e-05),
}  # fmt: skip


def rows(d5, d10, d11, d16, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (37.5685, 1.0005, 1.80518),  # 1
        (21.0977, 4.1763, 1.6968),
        (568.2017, 0.15, None),
        (33.1352, 1.6023, 1.6968),
        (57.4032, d5, None),  # 5
        (40.9868, 0.7, 1.72916),
        (4.7744, 3.5737, None),
        (-12.1975, 0.7, 1.48749),
        (7.2811, 1.7049, 1.84666),
        (16.9962, d10, None),  # 10
        (0.0, d11, None),
        (7.3259, 2.4197, 1.6779),
        (22.9132, 0.15, None),
        (11.3567, 0.75, 1.84666),
        (5.4643, 4.4044, 1.48749),  # 15
        (-13.099, d16, None),
        (7.7285, 1.0, 1.51633),
        (10.0613, d18, None),
        (0.0, 1.6, 1.5242),
        (0.0, 2.9, 1.54771),  # 20
        (0.0, 1.2, None),
        (0.0, 0.75, 1.48749),
        (0.0, d23, None),  # 23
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
