"""US7643219B2/example-3: eight-element zoom at five positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import Conic, EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 3.35, 40.57, 0.3, 13.26, 4.26, 7.391386),
    2: (7.86, 3.79, 24.95, 4.74, 9.88, 6.23, 7.596386),
    3: (17.01, 5.23, 12.035, 9.73, 5.41, 13.75, 6.902541),
    4: (17.01, 5.23, 12.035, 9.73, 5.41, 13.75, 6.902541),
    5: (49.26, 5.0, 4.225, 22.08, 1.46, 13.69, 4.93462),
}

ASPHERES = {  # K = 0; A4, A6, A8, A10
    3: (1.43757e-05, -1.3613e-08, 0.0, 0.0),
    4: (1.21703e-03, -5.46492e-05, 1.04169e-06, -7.77129e-09),
    5: (1.04613e-03, 3.25777e-05, -2.65926e-06, -1.84775e-08),
    8: (-4.17728e-04, -2.92962e-05, 4.40061e-07, -4.99489e-09),
    10: (-1.10207e-03, -2.77492e-05, -3.77816e-06, -7.30453e-08),
    11: (9.87282e-04, -6.65232e-05, 2.56751e-06, -2.7458e-08),
    13: (-1.52619e-05, 8.16567e-05, 0.0, 0.0),
}


def rows(d3, d8, d13, d15):
    """radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 15."""
    return [
        (21.257, 0.8, (1.94595, 17.98)),
        (18.209, 3.85, (1.497, 81.54)),
        (-66.917, d3, None),
        (-22.219, 0.8, (1.76802, 49.24)),
        (5.481, 1.89, None),
        (74.445, 1.6, (1.94595, 17.98)),
        (-23.299, 0.6, (1.76802, 49.24)),
        (215.699, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (4.226, 2.35, (1.497, 81.54)),
        (-16.223, 0.1, None),
        (5.044, 0.7, (2.0017, 20.64)),
        (3.439, d13, None),
        (-21.102, 1.6, (1.51825, 64.14)),
        (-8.879, d15, None),  # conic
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
        if number == 9:
            sm.set_stop()
        if number in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=0.0, coefs=[0.0, *ASPHERES[number]]  # starts with r^2
            )
        if number == 15:
            sm.ifcs[sm.cur_surface].profile = Conic(r=radius, cc=-2.836)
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
