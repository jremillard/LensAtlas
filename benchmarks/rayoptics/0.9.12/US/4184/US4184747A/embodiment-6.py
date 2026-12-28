"""US4184747A/embodiment-6: microscope objective, 8 elements, 1 mm, NA 0.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.4

ROWS = [  # radius (0 is flat), thickness, index
    (-1.2313, 0.1912, 1.6223),  # 1
    (5.2779, 0.7503, 1.72),
    (-1.9104, 4.0201, None),
    (3.5266, 0.6867, 1.4925),
    (-2.1579, 0.2418, 1.80741),  # 5
    (-276.3533, 0.0349, None),
    (2.3788, 0.8602, 1.4925),
    (-1.8018, 0.3042, 1.58406),
    (-13.4725, 0.0239, None),
    (1.3574, 0.4179, 1.4925),  # 10
    (6.7428, 0.0239, None),
    (0.9872, 0.9893, 1.8061),
    (0.5416, 0.1608, None),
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
