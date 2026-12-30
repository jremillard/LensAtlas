"""Zoom lens, 14 elements, 4.15 to 141.65 mm, f/3.24 to 5.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.21  # no value depends on it

POSITIONS = {  # d5, d11, d18, d21, d25
    1: (0.957, 38.89, 6.83, 5.095, 2.507162),
    2: (24.468, 11.816, 8.362, 20.828, 2.565439),
    3: (44.454, 1.857, 16.157, 25.304, 2.59359),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 8.4203098e-05, -3.7506313e-07, 3.1714128e-08, -3.6749906e-10),
    13: (0.0192, -4.8766973e-05, -1.3321288e-07, 3.0172647e-09, -1.9794136e-10),
    18: (0.0, 0.00017150084, 1.9458234e-06, 8.5501879e-08, 0.0),
    22: (0.0, -0.0015044471, 5.5604525e-05, -2.3243027e-06, -6.592971e-10),
    23: (0.0, -0.0021486983, 0.00012910881, -5.7900978e-06, 7.7972516e-08),
}  # fmt: skip


def rows(d5, d11, d18, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (70.943, 1.4, 1.91082),  # 1
        (35.473, 5.025, 1.497),
        (-862.664, 0.1, None),
        (34.115, 4.286, 1.618),
        (155.225, d5, None),  # 5
        (-499.848, 0.7, 1.90366),
        (9.011, 5.209, None),
        (-15.202, 0.118, 1.5179),
        (-15.437, 0.6, 1.85135),
        (15.988, 2.365, 1.94595),  # 10
        (-40.505, d11, None),
        (0.0, 1.15, None),
        (9.533, 2.815, 1.72903),
        (-22.443, 3.91, 1.83481),
        (13.103, 0.903, None),  # 15
        (15.256, 2.5, 1.90366),
        (7.375, 1.828, 1.62263),
        (-67.295, d18, None),
        (12.51, 2.474, 1.57098),
        (-64.719, 0.7, 1.90366),  # 20
        (39.234, d21, None),
        (-52.951, 1.8, 1.53048),
        (-26.122, 0.6, None),
        (0.0, 0.6, 1.5168),
        (0.0, d25, None),  # 25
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
