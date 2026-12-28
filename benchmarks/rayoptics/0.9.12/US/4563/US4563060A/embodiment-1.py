"""US4563060A/embodiment-1: microscope objective, 10 elements, 1 mm, NA 0.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.8

ROWS = [  # radius (0 is flat), thickness, index
    (-0.7274, 0.239, 1.62094),  # 1
    (10.9735, 0.302, 1.80514),
    (-1.0679, 0.013, None),
    (0.7436, 0.315, 1.497),
    (1.9544, 0.151, 1.73997),  # 5
    (0.6617, 0.44, None),
    (-0.6749, 0.365, 1.73997),
    (1.5431, 0.554, 1.497),
    (-1.2709, 0.088, None),
    (3.6045, 0.189, 1.6889),  # 10
    (2.6012, 0.491, 1.497),
    (-2.165, 0.214, None),
    (2.4991, 0.403, 1.497),
    (-6.9456, 0.024, None),
    (1.4178, 0.315, 1.77248),  # 15
    (2.4858, 1.421, None),
    (0.0, 0.126, 1.523),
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
