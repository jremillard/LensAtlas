"""Zoom lens, 22 elements, 45 to 140 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 31
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d25, d30
    1: (1.5, 31.63, 11.5),
    2: (23.19, 20.74, 0.69),
    3: (32.54, 2.38, 9.7),
}


def rows(d17, d25, d30):
    """Surfaces 1 to 42: radius (0 is flat), thickness, index."""
    return [
        (-204.79851, 2.5, 1.696797),  # 1
        (133.93464, 0.2, None),
        (91.69315, 3.72815, 2.10205),
        (116.67681, 4.63519, None),
        (-3328.10384, 2.5, 1.696797),  # 5
        (268.15995, 2.0, None),
        (244.03004, 8.4098, 1.620411),
        (-130.7, 3.0, 1.654115),
        (-200.5, 17.84704, None),
        (157.56595, 2.85, 1.84666),  # 10
        (65.4297, 0.59717, None),
        (66.79239, 11.66371, 1.496999),
        (-229.34107, 0.19, None),
        (69.82956, 9.08594, 1.48749),
        (1197.68869, 0.19, None),  # 15
        (84.5368, 6.59855, 1.620411),
        (345.20662, d17, None),
        (115.60141, 1.425, 1.772499),
        (25.80886, 6.09645, None),
        (-64.68927, 1.33, 1.58913),  # 20
        (95.85406, 1.14, None),
        (41.92068, 6.12593, 1.84666),
        (-484.67721, 2.5217, None),
        (-47.97539, 1.235, 1.729157),
        (152.99974, d25, None),  # 25
        (116.05829, 5.58544, 1.58913),
        (-55.39353, 0.12825, None),
        (91.69957, 8.25612, 1.496999),
        (-41.41239, 1.33, 1.800999),
        (-249.24669, d30, None),  # 30
        (0.0, 2.91177, None),
        (33.09875, 7.50204, 1.620411),
        (145.56585, 9.56548, None),
        (-121.47875, 3.89638, 1.805181),
        (-24.72443, 1.5, 1.737999),  # 35
        (28.08335, 8.73653, None),
        (-118.63157, 6.43084, 1.496999),
        (-22.0, 0.7484, None),
        (-21.49045, 1.5, 1.816),
        (-31.01771, 8.02212, None),  # 40
        (55.68313, 4.88195, 1.58913),
        (-407.26788, 45.96507, None),  # 42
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
