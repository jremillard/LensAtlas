"""US4640586A/embodiment-5: stereo microscope objective, 7 elements, 49.98 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 6.24742

ROWS = [  # radius (0 is flat), thickness, index
    (215.374, 6.0, 1.72),  # 1
    (-149.6, 7.0, None),
    (-29.424, 4.6, 1.71852),
    (75.023, 16.1, 1.64769),
    (-35.162, 0.2, None),  # 5
    (64.058, 12.2, 1.497),
    (-64.058, 4.4, 1.6765),
    (44.106, 4.1, None),
    (92.646, 6.9, 1.497),
    (-146.175, 0.2, None),  # 10
    (40.922, 13.0, 1.48749),
    (-116.54, 42.29, None),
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
out["bf"] = float(lens.bfl)
print(json.dumps(out))
