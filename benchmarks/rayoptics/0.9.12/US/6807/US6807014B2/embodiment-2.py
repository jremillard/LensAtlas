"""Zoom photo system for a microscope, 45 to 900 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d12, d18
    1: (151.643, 1.5, 5.057, 6.544),
    2: (46.2, 59.788, 45.224, 13.532),
    3: (40.821, 91.28, 1.008, 31.636),
}


def rows(d6, d9, d12, d18):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (0.0, 171.0, None),  # 1
        (66.6272, 3.0, 1.834),
        (32.7099, 4.7856, 1.48749),
        (144.8633, 0.3, None),
        (43.4766, 4.9224, 1.48749),  # 5
        (-247.7255, d6, None),
        (224.5351, 2.8629, 1.6779),
        (19.6414, 1.9606, 1.64769),
        (41.213, d9, None),
        (32.0373, 2.2168, 1.68893),  # 10
        (23.0472, 2.7845, 1.497),
        (-56.8075, d12, None),
        (0.0, 1.5, None),
        (58.8783, 1.937, 1.48749),
        (-723.778, 0.1, None),  # 15
        (8.5331, 1.0819, 1.834),
        (5.6682, 2.5777, 1.497),
        (-68.5936, d18, None),
        (-25.0547, 1.8, 1.79952),
        (4.4807, 2.0, 1.755),  # 20
        (7.9235, 2.4631, None),
        (-11.5664, 2.0, 1.755),
        (37.7158, 3.8464, 1.48749),
        (-7.5353, 0.4986, None),
        (14.991, 2.62, 1.788),  # 25
        (83.5118, 24.9988, None),  # 26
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
