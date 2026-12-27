"""US8786956B2/example-4: 13-element wide-angle zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d6, d19, d21, d25
    (9.225, 3.6, 49.536, 23.324, 1.6, 5.088, 1.997187),
    (12.728, 4.031, 40.355, 11.212, 3.861, 7.819, 1.996071),
    (17.55, 4.6, 31.643, 2.214, 7.736, 10.338, 1.994803),
]

ASPHERES = {  # K, A4, A6, A8, A10, A12, A14
    1: (0.0, 3.80764e-05, -2.19432e-07, 7.5158e-10, -1.96686e-12, 3.95921e-15, -4.30564e-18),
    2: (0.0, 1.25436e-05, -1.53983e-07, -1.32273e-09, 1.74663e-12, 2.24454e-14, -9.49444e-17),
    22: (0.0, -3.50645e-05, 3.9787e-07, -7.36462e-09, 6.81525e-11, -2.44075e-13, 0.0),
}


def rows(d6, d19, d21, d25):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 25."""
    return [
        (90.866, 2.6, (1.8086, 40.41)),
        (17.25, 7.148, None),
        (-48.312, 1.2, (1.618, 63.38)),
        (16.295, 3.62, None),
        (27.915, 3.486, (1.72825, 28.31)),
        (-167.542, d6, None),
        (19.775, 0.9, (1.84666, 23.78)),
        (10.918, 2.285, (1.59551, 39.23)),
        (-36.732, 2.867, None),
        (0.0, 3.121, None),  # 10, stop
        (-11.617, 2.368, (1.75211, 25.05)),
        (15.922, 3.523, (1.92286, 20.88)),
        (-16.944, 0.2, None),
        (377.249, 3.485, (1.49699, 81.47)),
        (-10.77, 0.8, (1.84666, 23.78)),
        (-21.579, 0.2, None),
        (43.274, 0.8, (1.90366, 31.31)),
        (12.509, 4.209, (1.49699, 81.47)),
        (-33.711, d19, None),
        (102.175, 0.8, (1.48749, 70.45)),
        (33.685, d21, None),
        (44.306, 2.223, (1.58313, 59.38)),
        (-512.317, 11.0, None),
        (0.0, 3.0, (1.5168, 64.2)),
        (0.0, d25, None),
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
        if number == 10:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for i, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{i}"] = fod.efl
    out[f"bf_{i}"] = fod.bfl
    if i == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
