"""Camera lens, 11 elements, 34.71 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (162.044, 2.42, 1.75519),  # 1
    (1370.158, 0.2, None),
    (26.391, 4.47, 1.497),
    (301.416, 0.2, None),
    (25.288, 4.9, 1.618),  # 5
    (56.743, 2.35, None),
    (95.884, 5.0, 1.72046),
    (10.288, 6.88, None),
    (0.0, 3.93, None),
    (-12.618, 2.0, 1.51633),  # 10
    (47.187, 10.54, 1.497),
    (-17.789, 3.25, None),
    (67.659, 2.0, 1.48749),
    (31.752, 8.62, 1.43857),
    (-27.667, 0.73, None),  # 15
    (29.79, 8.88, 1.497),
    (-1942.561, 1.58, None),
    (36.22, 10.17, 1.497),
    (-27.002, 1.5, 1.7495),
    (60.029, 7.0, None),  # 20
    (0.0, 2.0, 1.5168),
    (0.0, 2.4, None),  # 22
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
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in ROWS[19:-1])
print(json.dumps(out))
