"""Zoom lens, 20 elements, 16.4 to 48.6 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.82  # no value depends on it

POSITIONS = {  # d5, d11, d14, d20, d25, d32
    1: (1.0, 10.133, 17.453, 2.0, 10.344, 37.004041),
    2: (13.764, 7.581, 7.477, 6.726, 5.622, 47.896888),
    3: (34.142, 6.947, 2.0, 10.344, 2.0, 60.357299),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.13949e-05, -1.29877e-08, 1.78064e-11, -7.48111e-15),
    18: (0.0, -7.64091e-06, -5.79808e-09, -2.39943e-11, 1.32093e-14),
    26: (0.0, -8.66387e-06, -2.62725e-10, 6.88313e-11, -1.98047e-13),
}  # fmt: skip


def rows(d5, d11, d14, d20, d25, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (2691.58, 2.4, 1.94595),  # 1
        (236.756, 3.54, 1.804),
        (5547.365, 0.15, None),
        (72.41, 6.02, 1.804),
        (230.547, d5, None),  # 5
        (95.297, 0.05, 1.5164),
        (64.508, 1.5, 1.804),
        (17.355, 9.98, None),
        (-50.114, 1.4, 1.804),
        (25.471, 7.21, 1.69895),  # 10
        (-45.259, d11, None),
        (-27.255, 1.4, 1.6516),
        (51.605, 3.55, 1.90366),
        (-486.016, d14, None),
        (37.238, 5.71, 1.59522),  # 15
        (-56.263, 1.0, None),
        (0.0, 0.2, None),
        (43.481, 5.28, 1.59201),
        (-51.709, 1.4, 1.94595),
        (-216.709, d20, None),  # 20
        (-226.901, 1.4, 1.90525),
        (107.748, 0.91, None),
        (2425.35, 1.4, 1.8919),
        (26.148, 3.55, 1.94595),
        (89.414, d25, None),  # 25
        (74.669, 0.08, 1.5164),
        (78.667, 1.4, 1.92119),
        (32.953, 8.72, 1.497),
        (-28.987, 0.15, None),
        (41.11, 3.4, 1.497),  # 30
        (535.828, 1.4, 1.90043),
        (159.099, d32, None),  # 32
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
