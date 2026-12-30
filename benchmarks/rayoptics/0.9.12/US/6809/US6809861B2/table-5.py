"""End lens of the illumination of a stereo microscope, 90 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 480.0  # nm
STOP = 2
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 10.0, None),  # 1
    (0.0, -10.0, None),
    (55.145, 2.5, 1.60711),
    (27.637, 11.0, None),
    (0.0, 15.0, 1.52236),  # 5
    (0.0, 15.0, 1.52236),
    (0.0, 5.0, None),
    (0.0, 8.5, 1.49267),
    (-41.831, 8.0, None),
    (0.0, 16.0, 1.52236),  # 10
    (0.0, 16.0, 1.52236),
    (0.0, 6.5, None),
    (119.5, 8.5, 1.49267),
    (0.0, 3.5, None),
    (0.0, 16.0, 1.52236),  # 15
    (0.0, 16.0, 1.52236),
    (0.0, 78.0, None),  # 17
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
