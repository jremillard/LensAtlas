"""Zoom lens, 10 elements, 4.43 to 61.89 mm, f/3.29 to 5.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d17, d19
    1: (0.4, 18.471, 5.43, 4.861),
    2: (8.276, 3.498, 3.491, 13.877),
    3: (18.712, 1.333, 23.743, 4.652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.3844, -0.00115854, -4.36641e-05, -1.34805e-06, -1.01686e-07),
    14: (0.0, -8.55484e-06, -1.40015e-05, -1.80618e-06, 7.2019e-08),
    18: (0.0, 7.65238e-05, -5.83692e-06, 2.26681e-08, 1.7255e-09),
    19: (0.0, 0.00013337, -1.01203e-05, 1.62454e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (27.179, 0.9, 1.90366),  # 1
        (18.778, 3.518, 1.497),
        (92.739, 0.1, None),
        (19.167, 2.725, 1.59282),
        (71.461, d5, None),  # 5
        (46.73, 0.57, 1.883),
        (5.409, 3.101, None),
        (-20.159, 0.57, 1.883),
        (20.159, 0.303, None),
        (12.786, 1.406, 1.94595),  # 10
        (474.661, d11, None),
        (0.0, 0.417, None),
        (6.636, 2.43, 1.58313),
        (-14.895, 0.1, None),
        (6.274, 1.28, 1.497),  # 15
        (-32.927, 0.42, 1.6727),
        (4.281, d17, None),
        (15.232, 1.673, 1.58313),
        (-92.982, d19, None),
        (0.0, 0.8, 1.5168),  # 20
        (0.0, 0.81, None),  # 21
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
