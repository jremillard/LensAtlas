"""Zoom lens, 6 elements, 36.01 to 77.07 mm, f/4.4 to 6.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d13
    1: (9.64, 14.27648),
    2: (3.42, 36.21379),
    3: (0.05, 61.58989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, -0.0001014, 1.832e-06, 1.962e-08, 3.655e-10, -1.033e-11, -6.551e-14),
    2: (0.0, -3.027e-05, 1.928e-06, 1.354e-08, 6.466e-10, -6.909e-12, -2.016e-13),
    4: (0.0, -3.02e-05, -4.093e-07, -1.505e-09, 9.523e-11, -1.208e-12, -8.118e-14),
    11: (-1.0, 1.672e-05, -1.786e-07, -1.277e-09, -5.269e-12, -1.302e-14, 1.216e-15),
    12: (-1.0, 4.083e-05, -1.527e-07, -6.321e-09, 3.343e-12, 3e-13, -4.536e-16),
}  # fmt: skip


def rows(d9, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-22.12, 1.38, 1.5949),  # 1
        (-20.7, 2.0, None),
        (0.0, 3.57, None),
        (-26.01, 1.38, 1.5949),
        (43.83, 0.14, None),  # 5
        (40.45, 3.2, 1.4938),
        (-19.5, 0.1, None),
        (196.79, 3.2, 1.4938),
        (-15.32, d9, None),
        (-29.12, 3.38, 1.5949),  # 10
        (-13.11, 2.8, None),
        (-9.78, 1.84, 1.5387),
        (53.5, d13, None),  # 13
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["back_1"] = None  # this program cannot calculate it
out["back_2"] = None  # this program cannot calculate it
out["back_3"] = None  # this program cannot calculate it
print(json.dumps(out))
