"""Zoom lens, 16 elements, 18.3 to 196 mm, f/3.32 to 5.95. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d14, d23, d28
    1: (2.00001, 31.55579, 9.40857, 39.000071),
    2: (32.05608, 9.21847, 4.33178, 78.752818),
    3: (59.1362, 1.0, 3.16583, 89.563942),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.4689e-05, -5.0049e-08, 2.3933e-10, -5.1451e-13),
    21: (-6.497, 2.6362e-06, -3.0292e-08, 4.3567e-10, -1.8745e-12),
    24: (9.2988, -3.8684e-05, -2.1002e-08, -6.0877e-10, -1.9087e-12),
    25: (-1.5656, -1.5036e-05, -3.4027e-08, -2.1535e-10, -1.7412e-12),
}  # fmt: skip


def rows(d5, d14, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (105.961, 2.0, 1.84666),  # 1
        (71.326, 7.5407, 1.496999),
        (-1309.8498, 0.2, None),
        (62.74, 5.634, 1.603001),
        (172.3159, d5, None),  # 5
        (3247.3313, 0.2, 1.55389),
        (350.0, 1.4, 1.816),
        (15.5519, 7.2691, None),
        (-38.1063, 1.4, 1.816),
        (58.2259, 0.2096, None),  # 10
        (39.9359, 4.0201, 1.84666),
        (-38.0549, 0.6961, None),
        (-28.7047, 1.4, 1.816),
        (-92.9967, d14, None),
        (0.0, 0.5, None),  # 15
        (41.2957, 2.7565, 1.48749),
        (-49.312, 0.4901, None),
        (20.9493, 4.621, 1.496999),
        (-41.7503, 1.4, 1.85026),
        (170.2856, 2.2624, None),  # 20
        (-68.7491, 1.8465, 1.84666),
        (-31.9511, 1.4, 1.816),
        (107.0149, d23, None),
        (54.7472, 7.6656, 1.583129),
        (-19.8886, 0.2, None),  # 25
        (-80.6973, 3.5979, 1.639999),
        (-16.9513, 1.6279, 1.806098),
        (447.1115, d28, None),  # 28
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
