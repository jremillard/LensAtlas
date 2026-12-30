"""Zoom lens, 19 elements, 1 to 11.4 mm, f/1.96 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 16
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d15, d25, d30, d36
    1: (0.167, 6.515, 1.648, 0.167, 0.711266),
    2: (4.384, 2.299, 0.957, 0.858, 0.71061),
    3: (6.133, 0.549, 1.369, 0.447, 0.709747),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20
    20: (335797.6651, 7.874170801e-06, -0.01064745673, -0.002774428911, 0.001812377568, 0.0004759107557, -0.002580608035, -0.0008402524262, 0.0009839300185, -0.0007324262494, 0.002356602459, 0.00153285593, -0.001383373294, -0.004020855944, 0.002132614393, -0.0002857024648, 0.002658955619, -0.002543405426, 0.0007360485705),
    29: (-0.6186009952, -0.0002190719798, -0.002957542372, -0.0003051085888, 0.0001229349757, 4.791551624e-05, -1.636146624e-05, -1.929226381e-05, -6.547370582e-06, -1.522303363e-06, 5.283315209e-06, 4.898852341e-07, -9.630407358e-07, -3.526965235e-06, -8.424492032e-07, -5.721118862e-08, 2.500804666e-06, 1.100279069e-06, -1.207419808e-06),
}  # fmt: skip


def rows(d7, d15, d25, d30, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, index."""
    return [
        (24.0369, 0.335, 1.855037),  # 1
        (10.4204, 1.465, 1.498457),
        (-422.8134, 0.017, None),
        (10.2882, 1.024, 1.659556),
        (44.7065, 0.017, None),  # 5
        (8.0649, 0.851, 1.694946),
        (18.0344, d7, None),
        (22.5358, 0.134, 1.88814),
        (1.7927, 0.902, None),
        (-7.0581, 0.667, 1.858889),  # 10
        (-2.3829, 0.136, 1.766465),
        (4.7526, 0.017, None),
        (3.0233, 0.657, 1.597093),
        (-565.4821, 0.136, 1.88511),
        (33.2075, d15, None),  # 15
        (0.0, 0.549, None),
        (5.7243, 0.134, 1.798233),
        (2.6118, 0.463, 1.85848),
        (20.1018, 0.167, None),
        (18892.9156, 0.258, 1.694165),  # 20
        (8.7467, 0.5, None),
        (4.8554, 0.548, 1.497854),
        (-2.9034, 0.119, None),
        (-16.8593, 0.134, 1.85873),
        (4.435, d25, None),  # 25
        (-2.5846, 0.134, 1.616282),
        (6.3842, 0.633, 1.500416),
        (-2.5911, 0.017, None),
        (3.7481, 0.603, 1.639315),
        (-6.3195, d30, None),  # 30
        (-12.2265, 0.134, 1.854952),
        (-21.7048, 0.204, 1.88814),
        (-11.4395, 0.084, None),
        (0.0, 4.017, 1.607181),
        (0.0, 0.845, 1.51825),  # 35
        (0.0, d36, None),  # 36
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
