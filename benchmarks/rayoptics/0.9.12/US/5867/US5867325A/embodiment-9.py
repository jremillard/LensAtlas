"""Zoom lens, 8 elements, 28.81 to 80.44 mm, f/3.6 to 7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d13, d17
    1: (16.6236, 6.909, 13.307699),
    2: (8.2806, 4.5256, 25.338205),
    3: (1.2806, 2.8711, 49.491017),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.4013e-06, 2.8237e-08, -3.8013e-10, 7.3182e-13),
    8: (0.0, -3.006e-05, 1.731e-08, -2.787e-09, 1.0544e-11),
}  # fmt: skip


def rows(d4, d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-86.5235, 1.4086, 1.79668),  # 1
        (18.5293, 3.2257, None),
        (23.108, 3.8417, 1.74),
        (62.4446, d4, None),
        (18.0979, 5.122, 1.48749),  # 5
        (-188.8233, 1.5367, None),
        (0.0, 1.9208, None),
        (21.6259, 5.4332, 1.56384),
        (-22.477, 1.2806, 1.86074),
        (-67.7695, 0.6403, None),  # 10
        (0.0, 3.6173, None),
        (82.0148, 1.2806, 1.84042),
        (24.1626, d13, None),
        (79.024, 4.9942, 1.6727),
        (-26.7277, 2.6359, None),  # 15
        (-12.848, 1.2806, 1.7481),
        (-81.4863, d17, None),  # 17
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
