"""US11175485B2/example-1: 18-element telephoto zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d5, d13, d25, d29, d33
    (72.1, 4.49, 16.98, 6.204, 30.0, 2.18, 21.418, 39.118101),
    (100.0, 4.86, 12.24, 21.15, 22.666, 3.742, 19.856, 46.450932),
    (292.0, 5.88, 4.22, 61.895, 2.0, 3.895, 19.703, 67.123012),
]


def rows(d5, d13, d25, d29, d33):
    """Radius (0 is flat), thickness, glass."""
    return [
        (109.487, 4.6, (1.48749, 70.31)),
        (0.0, 0.2, None),
        (101.18, 1.8, (1.62004, 36.4)),
        (49.8109, 7.2, (1.497, 81.61)),
        (385.8166, d5, None),
        (176.0187, 1.7, (1.6968, 55.52)),
        (31.368, 5.15, None),
        (32.6087, 5.5, (1.78472, 25.64)),
        (-129.7634, 1.447, None),
        (-415.4105, 1.3, (1.7725, 49.62)),
        (34.3083, 4.3, None),
        (-33.1502, 1.2, (1.85026, 32.35)),
        (-203.5644, d13, None),
        (70.904, 1.2, (1.801, 34.92)),
        (30.2785, 5.9, (1.64, 60.2)),
        (-70.1396, 1.5, None),
        (34.0885, 6.0, (1.48749, 70.31)),
        (-42.6106, 1.3, (1.8061, 40.97)),
        (401.2557, 2.7, None),
        (0.0, 14.11, None),  # 20, stop
        (350.0, 1.2, (1.834, 37.18)),
        (30.1592, 4.8, (1.5168, 63.88)),
        (-94.9908, 0.2, None),
        (66.3243, 2.8, (1.801, 34.92)),
        (-132.5118, d25, None),
        (-92.0997, 2.2, (1.80518, 25.45)),
        (-44.009, 6.5, None),
        (-36.9702, 1.0, (1.7725, 49.62)),
        (68.3346, d29, None),
        (-24.5, 1.4, (1.62004, 36.4)),
        (-41.1519, 0.2, None),
        (106.0, 3.8, (1.67003, 47.14)),
        (-106.0, d33, None),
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
        if number == 20:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{position}"] = fod.efl
    out[f"bf_{position}"] = fod.bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
