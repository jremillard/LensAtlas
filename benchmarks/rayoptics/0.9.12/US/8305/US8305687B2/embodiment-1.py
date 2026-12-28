"""US8305687B2/embodiment-1: eighteen-element telephoto zoom at two positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d9, d16, d21, d31
    1: (72.1, 2.9, 17.18, 2.52, 41.032, 11.101, 55.709),
    2: (203.6, 2.9, 5.89, 40.387, 2.193, 12.074, 55.576),
}


def rows(d9, d16, d21, d31):
    """Radius (0 is flat), thickness, (index, Abbe number) for surfaces 1 to 33."""
    return [
        (166.159, 2.2, (1.83481, 42.7)),
        (76.1, 10.0, (1.48749, 70.4)),
        (536.464, 0.1, None),
        (75.213, 7.5, (1.497, 81.6)),
        (196.258, 14.16, None),
        (79.852, 2.5, (1.7552, 27.5)),
        (60.168, 1.504, None),
        (70.364, 9.63, (1.56883, 56.0)),
        (0.0, d9, None),
        (0.0, 1.9, (1.7552, 27.5)),
        (34.203, 5.977, None),
        (-118.471, 1.8, (1.48749, 70.4)),
        (37.723, 7.0, (1.92286, 20.9)),
        (0.0, 2.322, None),
        (-66.898, 1.9, (1.8061, 40.7)),
        (0.0, d16, None),
        (-453.178, 5.0, (1.497, 81.6)),
        (-100.675, 0.2, None),
        (119.119, 8.0, (1.48749, 70.4)),
        (-49.011, 2.0, (1.7495, 35.0)),
        (-103.52, d21, None),
        (0.0, 1.0, None),  # 22, stop
        (47.456, 2.0, (1.80518, 25.5)),
        (24.773, 9.5, (1.6968, 55.5)),
        (81.283, 11.05, None),
        (56.143, 12.93, (1.84666, 23.8)),
        (-37.436, 3.0, (1.72342, 38.0)),
        (34.261, 10.463, None),
        (64.857, 9.0, (1.48749, 70.4)),
        (-28.132, 2.2, (1.84666, 23.8)),
        (-95.253, d31, None),
        (0.0, 3.0, (1.51872, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 22:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
print(json.dumps(out))
