"""US9664886B2/table-10: microscope tube lens, 7 elements, 180 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 22.5001

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 82.2, None),  # 1
    (109.277, 30.0, 1.497),
    (-257.1081, 3.8857, None),
    (48.498, 25.5599, 1.497),
    (-52.4895, 13.3563, 1.51633),  # 5
    (26.6665, 10.0652, None),
    (-53.2581, 35.0, 1.72047),
    (76.7859, 31.0012, 1.43875),
    (-135.6727, 4.8645, None),
    (150.0768, 10.8424, 1.59522),  # 10
    (-96.7851, 1.0, None),
    (115.4106, 3.696, 1.85026),
    (162.4912, 79.5913, None),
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
