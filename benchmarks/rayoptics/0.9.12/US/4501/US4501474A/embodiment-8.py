"""US4501474A/embodiment-8: microscope objective, 8 elements, 0.837 mm, NA 0.07. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.11718

ROWS = [  # radius (0 is flat), thickness, index
    (0.1373, 0.0717, 1.497),  # 1
    (-0.1053, 0.014, 1.50048),
    (-2.7517, 0.0023, None),
    (0.0941, 0.0116, 1.74),
    (0.0522, 0.0408, 1.497),  # 5
    (0.0848, 0.0204, None),
    (-0.1147, 0.0116, 1.55963),
    (0.535, 0.048, 1.5927),
    (-0.2189, 0.0546, None),
    (0.2204, 0.0118, 1.6583),  # 10
    (0.0699, 0.1768, None),
    (-0.4461, 0.0329, 1.741),
    (-0.1393, 0.14765, None),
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
