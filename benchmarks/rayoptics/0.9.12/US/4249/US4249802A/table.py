"""Camera for the back of the eye, 30 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (13.05, 7.0, 1.522489),  # 1
    (31.623, 4.8, 1.522489),
    (88.486, 99.5, None),
    (0.0, 43.0, 1.5168),
    (0.0, 17.0, None),  # 5
    (57.461, 3.5, 1.7618),
    (139.24, 15.3, None),
    (143.3, 3.5, 1.7618),
    (0.0, 13.8, None),
    (17.783, 8.5, 1.5168),  # 10
    (-25.119, 3.1, 1.784701),
    (27.582, 5.8, None),
    (-19.81, 2.0, 1.522489),
    (20.684, 8.5, 1.58267),
    (-25.3, 130.3, None),  # 15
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["image"] = focus(lens)
print(json.dumps(out))
