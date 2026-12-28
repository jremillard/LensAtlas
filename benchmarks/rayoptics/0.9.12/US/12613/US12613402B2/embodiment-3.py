"""US12613402B2/embodiment-3: microscope objective, 6 elements, 42.501 mm, NA 0.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 10.2002

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 8.387, None),  # 1
    (28.577, 3.709, 1.6584),
    (-59.781, 1.745, None),
    (-14.931, 1.498, 1.5168),
    (14.904, 3.036, None),  # 5
    (-1355.818, 6.079, 1.497),
    (-10.859, 0.647, None),
    (85.315, 3.53, 1.497),
    (-22.999, 1.655, None),
    (-11.352, 1.499, 1.7433),  # 10
    (57.167, 3.054, None),
    (66.871, 5.137, 1.497),
    (-13.38, 45.207, None),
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
