"""Camera lens, 12 elements, 1 mm, f/1.03. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (3.17554, 0.147782, 1.744),  # 1
    (1.72019, 0.373225, None),
    (5.39546, 0.683184, 1.744),
    (-1.82276, 0.1325, 1.72293),
    (-6.47118, 0.186613, None),  # 5
    (2.19333, 0.114355, 1.78831),
    (0.96524, 0.615604, None),
    (-1.51067, 1.206328, 1.5677),
    (-2.27995, 0.589354, None),
    (76.89089, 0.378144, 1.58215),  # 10
    (-4.93095, 0.054395, None),
    (1.94227, 0.672095, 1.76302),
    (-13.11638, 0.276209, None),
    (-6.06972, 0.092661, 1.84666),
    (1.73584, 0.300766, None),  # 15
    (-17.50515, 0.09004, 1.81003),
    (1.63509, 0.575886, 1.68714),
    (-3.44805, 0.002056, None),
    (3.83796, 0.27129, 1.69782),
    (-7.65103, 0.00254, None),  # 20
    (2.20451, 0.291411, 1.6289),
    (0.0, 1.5725, None),  # 22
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
