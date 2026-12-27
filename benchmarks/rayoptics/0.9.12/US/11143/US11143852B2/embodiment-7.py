"""US11143852B2/embodiment-7: twenty-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d5, d12, d18, d33
    1: (72.1, 4.5999, 16.3124, 16.5814, 23.399, 8.8244, 20.5),
    2: (149.9999, 5.0003, 7.939, 35.3224, 10.9912, 4.5645, 42.5702),
    3: (291.4997, 6.4501, 4.1494, 49.8583, 1.5, 2.6913, 71.2553),
}

ASPHERES = {  # K, A4, A6, A8, A10
    13: (0.0, -2.3909e-07, 9.32745e-10, 9.70513e-13, 4.73081e-17),
    25: (0.0, -8.30793e-06, -1.62953e-09, -7.69283e-11, 5.06491e-13),
}


def rows(d5, d12, d18, d33):
    """radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 35."""
    return [
        (99.4643, 4.7013, (1.48749, 70.24)),
        (1272.3853, 0.2, None),
        (112.1625, 1.2, (1.70154, 41.24)),
        (55.6158, 7.7447, (1.43875, 94.94)),
        (-539.4425, d5, None),
        (-247.1969, 1.2, (1.7432, 49.34)),
        (158.9413, 1.2, None),
        (-175.1592, 0.8, (1.7859, 44.2)),
        (33.2292, 3.3929, (1.92286, 20.88)),
        (93.205, 2.9489, None),
        (-47.1415, 1.0, (1.48749, 70.24)),
        (932.8063, d12, None),
        (52.7618, 0.25, (1.5146, 49.96)),
        (56.0006, 4.4355, (1.883, 40.8)),
        (-143.967, 0.6191, None),
        (64.0723, 7.0, (1.51633, 64.14)),
        (-42.9797, 1.0, (1.91082, 35.25)),
        (177.8962, d18, None),
        (0.0, 1.0, None),  # 19: stop
        (34.9841, 6.0, (1.48749, 70.24)),
        (-205.0838, 1.2, (1.92119, 23.96)),
        (48.87, 0.2, None),
        (30.6099, 5.8, (1.51633, 64.14)),
        (-300.777, 13.4699, None),
        (35.2632, 0.2, (1.5146, 49.96)),
        (35.4682, 5.7, (1.738, 32.33)),
        (-20.2725, 1.2, (1.83481, 42.74)),
        (28.1903, 4.2, (1.6727, 32.1)),
        (-81.7124, 1.5384, None),
        (-91.7124, 1.0, (1.8515, 40.78)),
        (53.603, 6.8506, None),
        (-17.4556, 1.0, (1.59522, 67.73)),
        (-31.2111, d33, None),
        (0.0, 2.5, (1.51633, 64.14)),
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
