"""Mapping lens, f = 200 inches, F/15, field 40 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (1396.696343, 67.419652, 1.484939),  # 1
    (1794.309924, 666.373547, None),
    (668.601304, 67.733342, 1.484939),
    (1013.976788, 4.248937, None),
    (729.221325, 31.043855, 1.693272),  # 5
    (541.423022, 578.117437, None),
    (-7966.506292, 68.199813, 1.484939),
    (-1073.304127, 8.466658, 1.693272),
    (-13787.251623, 1.71323, None),
    (0.0, 1.713865, None),  # 10
    (-11032.246008, 66.625699, 1.693272),
    (-2054.102978, 67.45163, 1.484939),
    (-2250.97025, 48.690225, None),
    (-2108.047905, 31.413679, 1.693272),
    (-1872.182844, 25.4, None),  # 15
    (-908.679107, 30.168494, 1.484939),
    (-972.293661, 126.697765, None),
    (-842.972025, 40.821407, 1.484939),
    (-728.225518, 4290.733862, None),  # 19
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
