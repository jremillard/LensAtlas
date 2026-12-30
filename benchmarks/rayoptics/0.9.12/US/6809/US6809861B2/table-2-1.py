"""Zoom illuminator for a fluorescence stereo microscope, 5.73 to 39.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 480.0  # nm
STOP = 13
EPD = 0.29  # no value depends on it

POSITIONS = {  # d5, d10, d34
    1: (34.59, 84.183, 15.3972),
    2: (78.559, 40.214, 16.79837),
    3: (114.231, 4.542, 15.93814),
}

ASPHERES = {  # surface: K, A4, A6, A8
    33: (-0.3326, -4.0808e-06, 2.5421e-08, -5.4149e-11),
}  # fmt: skip


def rows(d5, d10, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (0.0, 11.0, 1.52236),  # 1
        (0.0, 11.0, 1.52236),
        (0.0, 0.7, None),
        (26.279, 5.0, 1.49267),
        (50.943, d5, None),  # 5
        (59.166, 3.5, 1.49267),
        (-86.083, 0.5, None),
        (74.151, 6.3, 1.49267),
        (-19.074, 3.0, 1.60711),
        (-91.845, d10, None),  # 10
        (-13.205, 4.0, 1.52236),
        (-10.234, 23.3, None),
        (0.0, 18.412, None),
        (-31.135, 3.5, 1.52236),
        (-15.113, 32.015, None),  # 15
        (0.0, 10.0, 1.52236),
        (0.0, 10.0, 1.52236),
        (0.0, 15.0, None),
        (57.9, 3.0, 1.60711),
        (34.04, 46.359, None),  # 20
        (-24.498, 6.0, 1.52236),
        (-20.741, 17.715, None),
        (0.0, 4.0, 1.52967),
        (0.0, 0.6, None),
        (0.0, 4.0, 1.52967),  # 25
        (0.0, 8.0, None),
        (-30.1125, 3.0, 1.61799),
        (57.8565, 3.5, None),
        (112.8286, 15.9968, 1.52802),
        (-29.8272, 0.3, None),  # 30
        (33.6183, 9.6778, 1.49752),
        (76.0179, 0.2, None),
        (17.5066, 12.9515, 1.80953),
        (47.0729, d34, None),  # 34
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
print(json.dumps(out))
