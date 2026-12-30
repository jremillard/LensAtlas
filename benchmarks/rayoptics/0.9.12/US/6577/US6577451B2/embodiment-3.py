"""Rear converter behind a telephoto lens, 15 elements, 1.675 mm, f/5.36. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 0.084  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.42343, 0.07107, 1.77621),  # 1
    (3.85964, 0.0016, None),
    (0.30558, 0.054, 1.49845),
    (0.94549, 0.00973, None),
    (2.15041, 0.02033, 1.69416),  # 5
    (0.23598, 0.02393, None),
    (0.42167, 0.03333, 1.49845),
    (1.928, 0.03327, None),
    (-7.90178, 0.012, 1.6738),
    (0.1667, 0.0, None),  # 10
    (0.1667, 0.02667, 1.83932),
    (0.27822, 0.25294, None),
    (0.80694, 0.04, 1.56433),
    (-0.49884, 0.03713, None),
    (-0.22037, 0.01333, 1.72538),  # 15
    (-2.21253, 0.0032, None),
    (-1.32331, 0.06347, 1.77621),
    (-0.25914, 0.10667, None),
    (0.74076, 0.01333, 1.82017),
    (0.19723, 0.0, None),  # 20
    (0.19723, 0.07333, 1.59667),
    (-0.45742, 0.04, None),
    (-0.45229, 0.01533, 1.88815),
    (0.9237, 0.04541, None),
    (-0.25545, 0.01533, 1.88815),  # 25
    (-0.64337, 0.00333, None),
    (1.0387, 0.09786, 1.52033),
    (-0.20126, 0.0, None),
    (-0.20126, 0.02, 1.88815),
    (-0.26232, 0.41656, None),  # 30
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
