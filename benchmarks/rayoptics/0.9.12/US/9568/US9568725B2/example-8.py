"""Endoscope objective, 6 elements, 1.058 mm, f/3.003. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.053  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.4454, 1.88815),  # 1
    (1.3437, 1.0364, None),
    (-11.4435, 0.9802, 1.93429),
    (-5.2698, 0.4539, None),
    (0.0, 0.8909, 1.515),  # 5
    (0.0, 0.0668, None),
    (0.0, 0.6343, None),
    (9.7252, 1.5315, 1.88815),
    (-3.5438, 0.0978, None),
    (3.5342, 1.5343, 1.69979),  # 10
    (-1.885, 0.6595, 1.93429),
    (0.0, 0.5155, None),
    (22.2717, 1.0022, 1.51825),
    (0.0, 0.0223, 1.515),
    (0.0, 0.7795, 1.507),  # 15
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
