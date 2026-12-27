"""US9557542B2/example-2: 13-element zoom at five positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d6, d12, d20, d24
    1: (14.91, 5, 41.3975, 0.5, 27.37, 2, 17.47),
    2: (23.85, 5.77, 25.6105, 3.68, 16.79, 3.56, 20.78),
    3: (38.75, 6, 15.701, 11.24, 9.82, 6.28, 19.04),
    4: (62.6, 6.14, 9.737, 18.08, 4.51, 7.36, 18.71),
    5: (102.85, 6.42, 5.9705, 24.32, 1.5, 2, 27.27),
}

ASPHERES = {  # K, A4, A6, A8
    9: (0, -1.0953e-04, -2.91177e-07, 5.65193e-10),
    12: (0, -1.29027e-04, -5.97794e-08, 1.59623e-09),
    14: (-0.399, -1.13338e-05, 2.0457e-07, -3.24281e-09),
    20: (0, 9.21418e-05, 4.1841e-07, 2.17524e-09),
    23: (0, 2.08035e-05, -1.68061e-08, -5.0984e-10),
}


def rows(d6, d12, d20, d24):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 26."""
    return [
        (38.008, 1.4, (1.84666, 23.78)),
        (28.779, 0.1, None),
        (28.768, 7.64, (1.497, 81.61)),
        (256.188, 0.1, None),
        (35.694, 3.26, (1.64, 60.08)),
        (100.342, d6, None),
        (128.319, 0.8, (1.91082, 35.25)),
        (11.417, 5.4, None),
        (282.386, 0.9, (1.85135, 40.1)),
        (95.936, 2.71, (1.94595, 17.98)),
        (-26.56, 0.8, (1.864, 40.58)),
        (64.586, d12, None),
        (0.0, 1.0, None),  # stop
        (10.591, 4.09, (1.58313, 59.38)),
        (-84.334, 2.54, None),
        (19.558, 1.75, (1.497, 81.61)),
        (-21.089, 0.8, (1.90366, 31.32)),
        (10.407, 1.38, None),
        (13.255, 2.14, (1.8061, 40.92)),
        (-42.056, d20, None),
        (-2099.168, 0.8, (1.6968, 55.53)),
        (13.743, 2.0, None),
        (18.865, 1.62, (1.52542, 55.78)),
        (64.303, d24, None),
        (0.0, 2.66, (1.51633, 64.14)),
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
        if number == 13:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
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
