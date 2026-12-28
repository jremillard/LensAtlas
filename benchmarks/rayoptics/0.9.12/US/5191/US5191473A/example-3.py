"""US5191473A/example-3: microscope objective, 8 elements, 15.71 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.426

ROWS = [  # radius (0 is flat), thickness, index
    (130.308, 2.74, 1.85),  # 1
    (-64.411, 0.15, None),
    (9.877, 4.15, 1.497),
    (-11.917, 1.5, 1.527),
    (5.282, 5.56, None),  # 5
    (-6.82, 1.5, 1.508),
    (12.158, 5.8, 1.497),
    (-9.768, 0.15, None),
    (29.392, 6.76, 1.569),
    (-15.296, 0.55, None),  # 10
    (15.107, 5.29, 1.497),
    (-12.279, 3.0, 1.749),
    (103.185, 10.0, None),
]


def build(rows, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, index) in enumerate(rows, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if number == min(STOP, len(rows)):
            sm.set_stop()
    opm.update_model()
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS)
out = {}
out["f"] = float(lens.fl_obj)  # 1 / power, also if the last medium is not air
print(json.dumps(out))
