"""US10967794B2/example-5: ten-element wide-angle zoom at two positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d6, d17
    (2.3504, 3.0015, 72.0, 3.253, 2.02),
    (4.4811, 3.78383, 36.01, 0.3, 4.973),
]

ASPHERES = {  # K, A4, A6, A8, A10
    3: (0.0, -3.27472e-03, 4.49639e-04, -1.56421e-05, 3.34798e-08),
    4: (0.0, -3.59758e-03, 3.19579e-04, 1.88341e-06, 4.17795e-06),
    10: (0.0, -8.54935e-04, 4.91496e-04, -2.83361e-05, -8.00107e-05),
    18: (0.0, -2.53677e-02, 1.2447e-03, 1.55834e-04, -9.14708e-06),
    19: (0.0, -2.80105e-02, 1.84426e-03, 8.35264e-05, 5.03781e-07),
}


def rows(d6, d17):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 21."""
    return [
        (9.8494, 1.0, (1.8042, 46.5)),
        (3.6238, 2.6457, None),
        (-16.4751, 0.7, (1.8047, 41.0)),
        (3.331, 0.1494, None),
        (3.7163, 0.9625, (1.92286, 20.9)),
        (8.9555, d6, None),
        (4.6271, 0.688, (2.00069, 25.5)),
        (-64.73, 0.2677, None),
        (0.0, 0.2677, None),  # 9, stop
        (10.8236, 1.5476, (1.684, 31.3)),
        (-2.1089, 0.005, (1.56732, 42.8)),
        (-2.1089, 0.3, (2.00272, 19.3)),
        (5.7953, 0.3439, None),
        (11.95, 1.7317, (1.62041, 60.3)),
        (-3.6045, 0.2845, None),
        (5.6344, 1.0, (1.84666, 23.8)),
        (11.9495, d17, None),
        (39.5705, 0.8, (1.52996, 55.8)),
        (9.7258, 0.8524, None),
        (0.0, 0.7, (1.5168, 64.2)),
        (0.0, 0.1, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=angle > 45
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 9:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{i}"] = lens["analysis_results"]["parax_data"].fod.efl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{i}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
