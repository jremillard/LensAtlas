"""Camera lens, 10 elements, 1 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (2.233, 0.327, 1.7725),  # 1
    (5.706, 0.008, None),
    (1.522, 0.174, 1.834),
    (0.958, 0.181, None),
    (1.678, 0.121, 1.834),  # 5
    (0.72, 0.226, None),
    (3.029, 0.102, 1.835),
    (0.923, 0.308, None),
    (3.748, 0.341, 1.69895),
    (-2.877, 0.391, None),  # 10
    (-6.458, 0.537, 1.5168),
    (-1.096, 1.458, None),
    (-2.238, 0.333, 1.5168),
    (-0.736, 0.121, 1.84666),
    (-1.661, 0.063, None),  # 15
    (-22.733, 0.294, 1.58913),
    (-1.724, 0.008, None),
    (2.785, 0.26, 1.72),
    (982.874, 0.712, None),
    (0.0, 1.345, 1.5168),  # 20
    (0.0, -0.001187, None),  # 21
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
