"""Laser scanning lens, 7 elements, 50 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 632.8  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 18.387, None),  # 1
    (-28.368, 2.489, 1.51508),
    (71.718, 6.889, None),
    (-53.394, 9.714, 1.51508),
    (-39.242, 0.012, None),  # 5
    (141.442, 6.156, 1.51508),
    (-52.965, 10.082, None),
    (53.299, 6.927, 1.74969),
    (-386.46, 18.525, None),
    (57.416, 6.637, 1.51508),  # 10
    (-224.512, 1.5, None),
    (-67.889, 2.387, 1.80094),
    (34.006, 6.638, None),
    (200.683, 2.8, 1.74969),
    (-61.727, 30.163788, None),  # 15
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
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
print(json.dumps(out))
