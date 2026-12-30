"""Photographic lens, 16 elements, 8 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.1  # nm
STOP = 16
EPD = 0.4  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (75.464, 3.5, 1.7762),  # 1
    (37.173, 13.5, None),
    (653.666, 9.0, 1.48915),
    (-83.737, 0.2, None),
    (262.929, 2.4, 1.82548),  # 5
    (28.146, 1.04, None),
    (28.216, 13.5, 1.60718),
    (-104.871, 0.3, None),
    (41.68, 2.1, 1.88814),
    (21.541, 6.5, None),  # 10
    (43.716, 7.5, 1.81264),
    (-38.832, 2.1, 1.88814),
    (27.365, 43.17, None),
    (-66.789, 2.0, 1.72309),
    (28.47, 7.0, 1.7231),  # 15
    (-88.466, 13.2, None),
    (-85.462, 2.5, 1.81264),
    (74.53, 8.0, 1.5343),
    (-53.143, 3.7, None),
    (-129.855, 4.0, 1.48915),  # 20
    (-98.779, 0.2, None),
    (75.538, 6.5, 1.49845),
    (-83.118, 0.2, None),
    (71.723, 2.0, 1.85649),
    (41.188, 2.3, None),  # 25
    (53.646, 6.0, 1.49845),
    (-124.513, 0.2, None),
    (35.588, 7.0, 1.49845),
    (-2530.3, 2.0, None),
    (0.0, 33.0, 1.58566),  # 30
    (0.0, 13.2, 1.51872),
    (0.0, 8.280349, None),  # 32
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
# From surface 29, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[28:-1])
print(json.dumps(out))
