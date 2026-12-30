"""Camera lens, 5 elements, 4.6 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 5
EPD = 0.23  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (-87.415, 0.7, 1.62286),  # 1
    (3.5, 0.5, None),
    (9.973, 2.0, 1.83962),
    (-6.987, 1.3, None),
    (0.0, 1.3, None),  # 5
    (-4.519, 1.8, 1.83962),
    (-4.085, 0.1, None),
    (11.295, 1.0, 1.85504),
    (4.271, 0.2, None),
    (5.419, 2.3, 1.77621),  # 10
    (-8.344, 2.0, None),
    (0.0, 1.9, 1.51825),
    (0.0, 1.044871, None),  # 13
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[10:-1])
print(json.dumps(out))
