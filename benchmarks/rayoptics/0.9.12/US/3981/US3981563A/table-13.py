"""Camera lens, 10 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.5552, 0.185, 1.72),  # 1
    (6.838, 0.0039, None),
    (2.0441, 0.0976, 1.6388),
    (0.5834, 0.2844, None),
    (1.8802, 0.06, 1.60311),  # 5
    (0.8445, 0.1088, None),
    (55.6902, 0.2317, 1.68893),
    (-5.8786, 0.005, None),
    (1.1095, 0.0633, 1.7495),
    (0.567, 0.1137, None),  # 10
    (0.8306, 0.3912, 1.66998),
    (-2.5099, 0.1465, None),
    (6.6187, 0.1692, 1.62004),
    (-1.0407, 0.0678, 1.80518),
    (1.5955, 0.0569, None),  # 15
    (-5.6633, 0.125, 1.62135),
    (-0.7285, 0.0039, None),
    (-5.4685, 0.0846, 1.6388),
    (-1.3381, 1.75, None),  # 19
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
