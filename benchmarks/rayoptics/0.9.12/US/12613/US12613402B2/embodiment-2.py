"""US12613402B2/embodiment-2: microscope objective, 6 elements, 42.248 mm, NA 0.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.9845

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 1.942, None),  # 1
    (111.134, 6.933, 1.6584),
    (-23.684, 1.13, None),
    (-13.163, 2.596, 1.5168),
    (23.478, 1.6, None),  # 5
    (176.91, 9.596, 1.497),
    (-13.264, 0.5, None),
    (34.284, 7.507, 1.497),
    (-25.308, 1.642, None),
    (-15.462, 9.103, 1.7433),  # 10
    (14.871, 2.362, None),
    (22.161, 10.997, 1.497),
    (-14.687, 36.497, None),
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
