"""US6069744A/example-6: microscope objective, 16 elements, 1.2 mm, NA 0.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.44

ROWS = [  # radius (0 is flat), thickness, index
    (-13.6533, 0.5, 1.788),  # 1
    (5.8863, 2.0, 1.78472),
    (-2.8474, 0.5, 1.6445),
    (9.3403, 5.3531, None),
    (-2.1023, 2.1176, 1.874),  # 5
    (-6.0, 7.5471, 1.76182),
    (-6.7305, 1.7922, None),
    (-95.8225, 0.9946, 1.7185),
    (8.4854, 1.5023, None),
    (-319.9092, 5.4, 1.43875),  # 10
    (-5.9215, 1.5, 1.6134),
    (-16.1692, 0.2, None),
    (313.8411, 6.0, 1.43875),
    (-10.9328, 0.2, None),
    (-39.4909, 1.5, 1.6134),  # 15
    (14.6507, 6.5, 1.43875),
    (-29.5832, 0.2, None),
    (20.5622, 7.1, 1.43875),
    (-19.3544, 2.2, 1.6134),
    (23.439, 7.2, 1.43875),  # 20
    (-21.7292, 0.2, None),
    (27.9035, 2.7, 1.834),
    (52.0182, 0.2, None),
    (12.9167, 3.3, 1.834),
    (27.2302, 11.5, None),  # 25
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
