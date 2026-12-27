"""US10432870B2/table-12: 23-element telephoto zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618
HALF_FIELD = 3.954

POSITIONS = [  # focal length, F-number, d5, d10, d17, d21, d24
    (308.675, 5.768, 68.235, 37.096, 21.564, 11.33, 14.666),
    (424.019, 6.129, 85.837, 19.426, 21.633, 9.457, 16.539),
    (582.642, 6.489, 97.738, 1.0, 28.158, 2.067, 23.929),
]


def rows(d5, d10, d17, d21, d24):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 41."""
    return [
        (224.0638, 3.0, (1.80611, 40.73)),
        (97.8876, 12.047, (1.497, 81.61)),
        (2010.142, 0.3, None),
        (107.2356, 12.114, (1.497, 81.61)),
        (-1562.7396, d5, None),
        (-322.4481, 2.0, (1.72916, 54.67)),
        (66.576, 5.906, None),
        (-79.0361, 2.0, (1.53775, 74.7)),
        (89.7454, 4.279, (1.84666, 23.78)),
        (1411.1732, d10, None),
        (173.9808, 6.367, (1.497, 81.61)),
        (-89.7756, 0.3, None),
        (86.4438, 5.787, (1.497, 81.61)),
        (-283.5888, 0.3, None),
        (64.8192, 7.301, (1.497, 81.61)),
        (-116.5409, 1.8, (1.8919, 37.13)),
        (135.7988, d17, None),
        (64.0458, 1.5, (1.84666, 23.78)),
        (37.8489, 5.033, (1.62004, 36.3)),
        (2061.0242, 2.052, None),
        (0.0, d21, None),  # 21, stop
        (-839.1256, 2.638, (1.84666, 23.78)),
        (-74.8969, 1.0, (1.72916, 54.67)),
        (49.7222, d24, None),
        (-137.5818, 1.0, (1.92286, 20.88)),
        (30.8152, 3.93, (1.64769, 33.84)),
        (-29.2245, 1.109, None),
        (-305.8806, 3.693, (1.72047, 34.71)),
        (-17.4192, 1.0, (1.72916, 54.67)),
        (33.4726, 1.99, None),
        (37.5436, 4.852, (1.60342, 38.01)),
        (-19.7172, 1.0, (1.83481, 42.72)),
        (46.4857, 0.3, None),
        (28.1946, 3.4, (1.5927, 35.45)),
        (236.603, 19.954, None),
        (34.5155, 3.745, (1.58144, 40.89)),
        (87.3136, 10.762, None),
        (-27.4153, 1.5, (1.95375, 32.32)),
        (-47.5046, 26.001, None),
        (0.0, 2.5, (1.5168, 64.2)),
        (0.0, 1.0, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 21:
            sm.set_stop()
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{i}"] = lens["analysis_results"]["parax_data"].fod.efl
    if i == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
