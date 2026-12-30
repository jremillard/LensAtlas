"""Zoom lens, 5 elements, 38.09 to 69.89 mm, f/5.49 to 10.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d11
    1: (10.61, 7.092289),
    2: (5.499, 20.029245),
    3: (1.63, 38.003976),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.2662e-05, -3.2023e-07, 1.047e-09, -4.545e-12),
    8: (0.0, 3.9428e-05, 7.9603e-07, -1.5022e-08, 1.3151e-10),
}  # fmt: skip


def rows(d7, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-19.5652, 2.0588, 1.7552),  # 1
        (-39.3687, 0.2, None),
        (37.3468, 10.3615, 1.51633),
        (-17.7613, 2.1758, None),
        (3962.9778, 2.9868, 1.60311),  # 5
        (-68.0992, 1.0, None),
        (0.0, d7, None),
        (-120.0, 1.959, 1.60311),
        (-182.0, 8.4945, None),
        (-10.3856, 2.0911, 1.6968),  # 10
        (-23.2689, d11, None),  # 11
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
