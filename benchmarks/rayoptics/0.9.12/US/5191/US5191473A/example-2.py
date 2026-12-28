"""US5191473A/example-2: microscope objective, 8 elements, 16 mm, NA 0.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 9.6

ROWS = [  # radius (0 is flat), thickness, index
    (59.296, 2.95, 1.497),  # 1
    (-34.676, 0.15, None),
    (11.158, 4.1, 1.497),
    (-10.446, 3.0, 1.549),
    (5.251, 5.26, None),  # 5
    (-6.556, 1.5, 1.498),
    (8.021, 5.83, 1.497),
    (-9.683, 0.78, None),
    (36.859, 4.24, 1.569),
    (-14.718, 0.37, None),  # 10
    (15.281, 5.23, 1.497),
    (-12.545, 2.82, 1.743),
    (360.232, 11.0, None),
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
