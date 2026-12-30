"""Zoom lens, 8 elements, 28.8 to 68 mm, f/3.44 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18, d19
    1: (40.647, -0.21, 41.1),
    2: (11.428, 8.8, 48.588),
    3: (0.921, 11.8, 59.596),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 7.869e-06, 5.53e-09, 1.571e-11, 5.093e-14),
}  # fmt: skip


def rows(d8, d18, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 2.0, 1.5168),  # 1
        (0.0, 0.7, None),
        (166.62, 1.8, 1.77279),
        (22.658, 5.8, None),
        (66.081, 2.0, 1.50137),  # 5
        (27.945, 4.1, None),
        (33.728, 5.4, 1.68893),
        (167.208, d8, None),
        (0.0, 0.75, None),
        (42.441, 4.0, 1.48749),  # 10
        (-102.151, 0.1, None),
        (45.311, 3.1, 1.48749),
        (169.942, 1.0, None),
        (18.696, 5.5, 1.4645),
        (-78.099, 7.1, 1.80384),  # 15
        (16.734, 2.6, None),
        (284.772, 3.0, 1.56732),
        (-33.969, d18, None),
        (0.0, d19, None),  # 19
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
