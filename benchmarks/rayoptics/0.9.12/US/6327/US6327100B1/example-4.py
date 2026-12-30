"""Zoom lens, 9 elements, 38.9 to 150.7 mm, f/4.47 to 13.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d12, d18
    1: (2.0, 6.83851, 7.07),
    2: (7.95476, 3.06342, 24.2),
    3: (10.88922, 0.74148, 58.81),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.8195e-06, 4.004e-08, 1.4347e-09, 1.185e-11),
    5: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    8: (0.0, -0.00010497, -3.8779e-07, 2.1987e-08, -5.9028e-10),
    12: (0.0, 3.2108e-05, -2.8786e-06, 5.6865e-08, -6.9948e-10),
    13: (0.0, 0.00026508, -1.697e-06, 1.5329e-08, 4.0109e-10),
    16: (0.0, 3.3397e-05, -8.045e-07, 3.9388e-09, -5.157e-12),
}  # fmt: skip


def rows(d4, d12, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (12.8702, 2.8, 1.497),  # 1
        (-43.5173, 0.1, None),
        (-40.0133, 1.0, 1.788),
        (77.4627, d4, None),
        (-20.2947, 0.9, 1.788),  # 5
        (-708.2576, 0.9891, None),
        (0.0, 0.6, None),
        (54.5557, 1.6, 1.72825),
        (-16.9492, 2.882, None),
        (160.0718, 1.1, 1.80518),  # 10
        (11.7033, 4.9188, 1.48749),
        (-11.6707, d12, None),
        (-9.1737, 1.1, 1.788),
        (2375.0456, 0.1, None),
        (165.806, 5.3, 1.84666),  # 15
        (-17.731, 1.0407, None),
        (-14.7032, 1.2, 1.788),
        (-235.7498, d18, None),  # 18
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
