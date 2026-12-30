"""Display relay with beam splitter, 6 elements, 51.53 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import Conic
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it
DISTANCE = 148.0337  # of the object

ASPHERES = {  # surface: K
    7: (-0.32785,),
    8: (-47.05851,),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (-31.0, 2.918646, 1.54739),  # 1
    (75.76519, 5.070955, 1.4559),
    (-44.78, 1.22, None),
    (0.0, 3.52, 1.51823),
    (-44.0, 25.0, None),  # 5
    (0.0, 25.0, None),
    (23.80855, 14.63066, 1.52501),
    (-162.9895, 4.287965, None),
    (86.85466, 12.09253, 1.7552),
    (14.52471, 10.16369, None),  # 10
    (22.87601, 10.12802, 1.69363),
    (88.22126, 0.637177, None),
    (0.0, 18.16126, None),  # 13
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
        if i in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=ASPHERES[i][0])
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
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
