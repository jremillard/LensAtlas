"""US10976530B2/table-12: nineteen-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d5, d13, d27, d29
    1: (102.923, 5.19, 11.662, 32.033, 36.192, 6.214, 16.524),
    2: (200.0, 5.896, 5.988, 63.862, 11.886, 11.324, 27.16),
    3: (388.001, 6.54, 3.113, 101.28, 2.0, 2.184, 55.087),
}


def rows(d5, d13, d27, d29):
    """radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 35."""
    return [
        (386.9477, 1.8, (1.7725, 49.62)),
        (97.6787, 7.321, (1.497, 81.61)),
        (-550.8558, 0.3, None),
        (105.5622, 6.567, (1.497, 81.61)),
        (-871.1075, d5, None),
        (-193.0458, 2.721, (1.834, 37.34)),
        (-43.3651, 1.2, (1.6968, 55.46)),
        (115.33, 3.321, None),
        (-652.8259, 1.0, (1.6968, 55.46)),
        (74.7221, 3.451, None),
        (-44.0111, 1.2, (1.5168, 64.2)),
        (156.1033, 2.247, (1.74077, 27.76)),
        (-156.1033, d13, None),
        (89.7936, 4.889, (1.5168, 64.2)),
        (-37.5386, 1.2, (1.95375, 32.32)),
        (-103.9558, 0.3, None),
        (44.9129, 3.74, (1.60342, 38.01)),
        (-1026.9539, 15.254, None),
        (0.0, 7.274, None),  # 19: stop
        (-946.2941, 1.2, (1.90366, 31.31)),
        (29.8497, 5.717, (1.48749, 70.44)),
        (-45.4929, 0.3, None),
        (64.95, 4.965, (1.71736, 29.5)),
        (-31.777, 1.2, (1.91082, 35.25)),
        (462.1784, 0.301, None),
        (28.6878, 3.493, (1.48749, 70.44)),
        (113.9975, d27, None),
        (179.4149, 1.0, (1.6968, 55.46)),
        (31.5641, d29, None),
        (-275.4039, 3.17, (1.90366, 31.31)),
        (-51.4508, 9.383, None),
        (-46.1574, 1.2, (1.5168, 64.2)),
        (82.6773, 49.0, None),
        (0.0, 2.0, (1.5168, 64.2)),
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
        if number == 19:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
