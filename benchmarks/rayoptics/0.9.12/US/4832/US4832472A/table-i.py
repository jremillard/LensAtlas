"""Mapping lens, f = 200 inches, F/20, field 60 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1239.0739, 101.6, 1.484939),  # 1
    (1630.611547, 68.453203, None),
    (725.367993, 197.591324, 1.484939),
    (1056.26855, 4.248937, None),
    (761.841783, 31.043855, 1.693272),  # 5
    (534.971193, 703.749901, None),
    (-4019.481115, 30.324654, 1.484939),
    (-786.079352, 8.466658, 1.693272),
    (-10634.348531, 1.280058, None),
    (0.0, 1.713865, None),  # 10
    (-14135.280873, 73.947655, 1.693272),
    (-1626.650315, 78.357044, 1.484939),
    (-2142.885935, 2.526411, None),
    (-2297.03564, 31.413679, 1.693272),
    (-1821.210607, 10.16, None),  # 15
    (-946.747687, 30.168494, 1.484939),
    (-880.035324, 144.528311, None),
    (-730.687921, 40.821407, 1.484939),
    (-672.186413, 4248.70372, None),  # 19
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
