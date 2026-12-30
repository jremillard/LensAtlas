"""Zoom lens, 7 elements, 8 to 22.01 mm, f/2.9 to 5.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.4  # no value depends on it

POSITIONS = {  # d4, d12, d16
    1: (17.24, 8.35, 1.024196),
    2: (2.54, 22.53, 1.056154),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000127226, -4.24279e-06, 6.91615e-08, -4.5901e-10),
    2: (-2.97652, 0.00116035, -1.98461e-05, 2.9216e-07, -1.8758e-09),
    6: (-2.05687, 0.000912632, 1.28449e-06, 1.76127e-07, -6.06308e-09),
    7: (0.0, 0.000219604, -1.40534e-06, -3.97562e-07, -5.92886e-10),
    11: (-7.84182, 0.00191476, -8.33168e-05, -2.79911e-06, -1.41343e-08),
    12: (3.04364, 0.00308541, -2.91028e-05, -1.96259e-06, -6.18603e-09),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (122.385, 1.2, 1.78799),  # 1
        (6.628, 3.69, None),
        (12.656, 1.92, 1.80517),
        (27.326, d4, None),
        (0.0, 0.4, None),  # 5
        (6.558, 2.46, 1.6935),
        (-114.37, 0.48, None),
        (-441.38, 1.63, 1.72),
        (-14.892, 0.55, 1.84665),
        (44.943, 0.56, None),  # 10
        (999.779, 1.0, 1.72249),
        (21.416, d12, None),
        (312.978, 1.93, 1.48749),
        (-21.584, 3.52, None),
        (0.0, 1.08, 1.5168),  # 15
        (0.0, d16, None),  # 16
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
print(json.dumps(out))
