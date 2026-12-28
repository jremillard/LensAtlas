"""US10353184B2/example-2: 11-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d2, d4, d8, d9, d17, d19, d23
    1: (9.1916, 1.47835, 40.7514, 1.2064, 14.0381, 9.4153, 1.28, 8.4534, 1.2649, 1.389714),
    2: (15.2294, 2.90263, 27.4565, 9.1203, 8.0399, 4.7055, 1.06, 9.3286, 4.5656, 1.420159),
    3: (25.2334, 2.93935, 17.4227, 20.6916, 5.6507, 1.04, 1.06, 11.9184, 7.5743, 1.392935),
}

ASPHERES = {  # K, A4, A6, A8, A10, A12
    3: (0, 1.10992e-04, -1.09076e-06, 5.96665e-09, -1.3066e-11, 0),
    4: (-1.00747, 1.28912e-04, -3.94624e-07, -6.87567e-09, 6.27088e-11, 0),
    10: (0, -4.67657e-05, 1.01742e-07, -2.51862e-09, 3.20717e-12, 0),
    11: (0, 8.54964e-05, -7.75777e-08, -1.81776e-09, 7.63047e-12, 0),
    16: (0, 5.89949e-05, -4.47785e-07, 1.82654e-08, 0, 0),
    17: (0, 4.44027e-05, 1.55927e-07, 3.00317e-08, 0, 0),
    18: (-0.0265366, -7.82264e-05, -8.63165e-07, -1.30403e-08, 8.88161e-11, 4.02067e-19),
    19: (-48, -6.58926e-05, -1.39279e-06, -1.87165e-09, 2.66627e-11, -1.3128e-20),
    20: (-19.0001, -1.78892e-03, 4.94312e-05, -6.5424e-07, 2.99304e-09, -1.49374e-22),
    21: (-6.4294, -1.64267e-03, 5.04913e-05, -6.96189e-07, 3.17264e-09, 5.1539e-21),
}


def rows(d2, d4, d8, d9, d17, d19, d23):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 23."""
    return [
        (69.9677, 3.5973, (1.72916, 54.7)),
        (-469.5243, d2, None),
        (-68.7417, 1, (1.805, 40.9)),
        (16.0573, d4, None),
        (-10.6937, 0.3, (1.5168, 64.2)),
        (151.2506, 0.005, (1.56732, 42.8)),
        (151.2506, 1.1209, (2.00272, 19.3)),
        (-35.7331, d8, None),
        (0.0, d9, None),
        (14.3992, 5.6382, (1.55332, 71.5)),
        (-21.8734, 1.1537, None),
        (12.402, 3.705, (1.437, 95.1)),
        (-62.9664, 0.5, None),
        (-490.5106, 0.3, (1.84666, 23.8)),
        (10.5205, 1.6482, None),
        (14.8968, 1.9446, (1.58575, 59.5)),
        (78.4735, d17, None),
        (18.2354, 2.7717, (1.6355, 23.9)),
        (-313.0643, d19, None),
        (10.3679, 0.58, (1.6355, 23.9)),
        (6.7288, 1.9974, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d23, None),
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
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{position}"] = fod.efl
    out[f"bf_{position}"] = fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
    out[f"ih_{position}"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
