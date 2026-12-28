"""US12535649B2/objective-3: microscope objective, 13 elements, 3.6 mm, NA 0.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 5.904

ROWS = [  # radius (0 is flat), thickness, index
    (21.1397, 1.552, 1.8),  # 1
    (-8.9801, 2.814, 1.48749),
    (4.7575, 2.522, None),
    (-3.0206, 2.57, 1.65412),
    (-9.8501, 4.768, 1.56907),  # 5
    (-6.337, 0.2, None),
    (117.9018, 4.954, 1.43875),
    (-6.4238, 0.5, 1.6134),
    (10.6324, 4.205, 1.43875),
    (-18.8709, 0.25, None),  # 10
    (12.6408, 6.14, 1.43875),
    (-15.002, 1.56, 1.65412),
    (-52.3455, 0.2, None),
    (17.7012, 2.525, 1.6134),
    (7.8819, 6.006, 1.43875),  # 15
    (-38.6247, 0.15, None),
    (8.7229, 2.143, 1.56907),
    (23.7453, 0.2, None),
    (5.5117, 2.306, 1.883),
    (8.2556, 3.733, None),  # 20
    (0.0, 0.0, None),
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
out["fg1"] = float(build(ROWS[10:20]).fl_obj)
out["fg2"] = float(build(ROWS[0:10]).fl_obj)
print(json.dumps(out))
