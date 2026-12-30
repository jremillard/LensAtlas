"""Zoom lens, 18 elements, 1199.958 to 1699.929 mm, f/5.8 to 8.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d17, d24, d32, d34
    1: (84.617, 55.2948, 32.4719, 192.5896),
    2: (92.6506, 27.1697, 52.5601, 192.5892),
    3: (99.4616, 3.4633, 69.4517, 192.5886),
}


def rows(d17, d24, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, index."""
    return [
        (662.496, 15.5, 1.49782),  # 1
        (-1331.12, 2.0, None),
        (362.28, 27.0, 1.49782),
        (-594.822, 8.2, None),
        (-551.673, 7.0, 1.7495),  # 5
        (931.399, 0.3, None),
        (271.38, 19.0, 1.49782),
        (4380.755, 174.4226, None),
        (-725.319, 4.5, 1.80458),
        (-333.326, 3.8, 1.6968),  # 10
        (146.921, 9.0, None),
        (-707.821, 9.8, 1.80458),
        (-93.487, 2.8, 1.79631),
        (573.01, 16.1826, None),
        (2101.62, 4.2, 1.7495),  # 15
        (278.151, 11.6, 1.49782),
        (-133.619, d17, None),
        (145.569, 7.3, 1.74),
        (-188.766, 2.9, 1.7335),
        (103.723, 7.0, None),  # 20
        (-165.421, 3.7, 1.79668),
        (338.633, 0.1, None),
        (88.774, 4.0, 1.6727),
        (91.784, d24, None),
        (105.641, 8.9, 1.64),  # 25
        (-374.291, 4.0, 1.79631),
        (111.205, 5.0, None),
        (261.949, 8.1, 1.48749),
        (-182.824, 5.0, None),
        (179.824, 5.7, 1.48749),  # 30
        (-3937.673, 120.0, None),
        (0.0, d32, None),
        (0.0, 2.0, 1.5168),
        (0.0, d34, None),  # 34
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
