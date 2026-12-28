"""US6501603B2/embodiment-4: microscope objective, 17 elements, 9.005 mm, NA 0.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 16.9294

ROWS = [  # radius (0 is flat), thickness, index
    (12.2264, 3.6452, 1.62004),  # 1
    (57.328, 2.7692, 1.51633),
    (8.7467, 5.5, None),
    (-9.6596, 1.5, 1.52944),
    (31.5209, 6.5186, 1.43875),  # 5
    (-11.4024, 0.15, None),
    (12.9282, 3.0, 1.497),
    (26.396, 0.2, None),
    (9.8547, 4.8455, 1.43875),
    (-96.0772, 1.5, 1.52944),  # 10
    (6.6718, 6.5, None),
    (-6.3851, 1.5, 1.6134),
    (0.0, 8.0809, 1.497),
    (-10.3689, 0.15, None),
    (45.0735, 1.9, 1.52944),  # 15
    (13.0402, 8.8687, 1.43875),
    (-13.6959, 1.9, 1.52944),
    (-51.9571, 0.15, None),
    (18.5578, 7.0, 1.43875),
    (-16.3243, 1.9, 1.52944),  # 20
    (-45.4018, 0.15, None),
    (11.0264, 3.0, 1.497),
    (27.7022, 0.15, None),
    (6.4851, 5.6698, 1.755),
    (2.339, 1.65, 1.45853),  # 25
    (0.0, 2.05, 1.333),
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
