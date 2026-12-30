"""Camera lens, 10 elements, 1 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.5521, 0.185, 1.72),  # 1
    (6.8978, 0.0039, None),
    (2.045, 0.0976, 1.6388),
    (0.583, 0.2844, None),
    (1.8932, 0.06, 1.60311),  # 5
    (0.8414, 0.1088, None),
    (69.3067, 0.2318, 1.68893),
    (-5.9101, 0.005, None),
    (1.1174, 0.0633, 1.7495),
    (0.5685, 0.1137, None),  # 10
    (0.8083, 0.3906, 1.66998),
    (-2.404, 0.1465, None),
    (5.9476, 0.1692, 1.62004),
    (-0.6384, 0.0678, 1.80518),
    (1.6605, 0.0569, None),  # 15
    (-6.4209, 0.1396, 1.62135),
    (-0.6749, 0.0039, None),
    (-5.0481, 0.1027, 1.6388),
    (-1.4297, 1.76, None),  # 19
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
