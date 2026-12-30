"""Zoom illuminator for a fluorescence stereo microscope, 10 elements, 5.14 to 77.81 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 480.0  # nm
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

POSITIONS = {  # d3, d7, d27
    1: (43.12143, 120.32981, 15.37539),
    2: (124.52958, 38.92167, 16.93431),
    3: (154.62861, 8.82263, 17.23433),
}

ASPHERES = {  # surface: K, A4, A6, A8
    26: (-0.3326, -4.0808e-06, 2.5421e-08, -5.4149e-11),
}  # fmt: skip


def rows(d3, d7, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (86.644, 4.0, 1.49267),  # 1
        (0.0, 24.7, None),
        (0.0, d3, None),
        (0.0, 5.0, 1.49267),
        (-53.984, 2.0, None),  # 5
        (53.984, 5.0, 1.49267),
        (0.0, d7, None),
        (0.0, 6.0, 1.52955),
        (0.0, 8.0, None),
        (0.0, 3.5, 1.49267),  # 10
        (-17.93, 28.0, None),
        (37.291, 3.5, 1.49267),
        (-51.881, 68.688, None),
        (-28.981, 6.0, 1.52236),
        (-20.981, 8.7, None),  # 15
        (0.0, 4.0, 1.52967),
        (0.0, 0.6, None),
        (0.0, 4.0, 1.52967),
        (0.0, 8.0, None),
        (-30.1125, 3.0, 1.61799),  # 20
        (57.8565, 3.5, None),
        (112.8286, 15.9968, 1.52802),
        (-29.8272, 0.3, None),
        (33.6183, 9.6778, 1.49752),
        (76.0179, 0.2, None),  # 25
        (17.5066, 12.9515, 1.80953),
        (47.0729, d27, None),  # 27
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
