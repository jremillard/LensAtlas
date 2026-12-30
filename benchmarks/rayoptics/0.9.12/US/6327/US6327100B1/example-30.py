"""Zoom lens, 11 elements, 38.9 to 201.579 mm, f/4.8 to 15.627. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d5, d7, d10, d13, d15, d21
    1: (1.27, 2.0, 0.9, 2.99882, 0.15081, 10.03359, 7.116),
    2: (2.89033, 1.63, 2.73016, 1.44677, 0.1, 7.68677, 27.103),
    3: (0.77, 19.05125, 0.88, 13.21403, 0.42017, 0.55, 53.165),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -5.8379e-05, -3.4837e-07, 7.4622e-09, -1.0236e-10),
    5: (0.0, -5.6224e-05, -2.4072e-07, 5.206e-09, -6.5536e-11),
    6: (0.0, -2.0608e-05, -5.5658e-07, 1.098e-08, -1.4641e-10),
    9: (0.0, -2.6617e-05, 1.199e-08, 1.5381e-08, -3.7377e-10),
    13: (0.0, 6.9157e-05, 1.7878e-06, 1.9695e-09, 9.1711e-10),
    15: (0.0, 3.0974e-07, -9.7504e-07, -8.0093e-09, -4.7999e-12),
    16: (0.0, 0.00024183, 8.31e-07, -2.0799e-08, 1.6817e-10),
    19: (0.0, -9.273e-06, 8.2199e-07, -1.4913e-08, 7.4949e-11),
    20: (0.0, -5.6465e-05, 2.4101e-07, -6.8726e-09, 4.5832e-11),
}  # fmt: skip


def rows(d2, d5, d7, d10, d13, d15, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (16.5678, 1.05, 1.58144),  # 1
        (22.9631, d2, None),
        (-216.5376, 2.05, 1.497),
        (-11.5136, 0.5, 1.801),
        (-24.921, d5, None),  # 5
        (-17.6659, 0.9, 1.7725),
        (-88.9985, d7, None),
        (0.0, 0.6, None),
        (62.6527, 1.45, 1.69895),
        (-19.3662, d10, None),  # 10
        (-21.532, 0.65, 1.788),
        (11.5159, 2.25, 1.497),
        (-19.2137, d13, None),
        (27.5724, 4.1, 1.497),
        (-11.62, d15, None),  # 15
        (-11.5986, 0.73, 1.7725),
        (39.7469, 0.05, None),
        (46.2208, 3.45, 1.72151),
        (-23.2175, 3.77, None),
        (-11.2583, 0.55, 1.788),  # 20
        (-35.667, d21, None),  # 21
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
