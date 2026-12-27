"""US8824059B2/table-25: nine-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d7, d9, d17, d21
    1: (5.14, 2.8, 46.898, 3.0, 22.715, 10.612, 0.530339),
    2: (10.0, 3.7, 23.449, 1.442, 7.586, 17.692, 0.530854),
    3: (14.8, 4.6, 23.449, 1.242, 2.431, 24.185, 0.529922),
}

ASPHERES = {  # K = 0; A4, A6, A8
    3: (-1.048e-04, -7.507e-07, -7.366e-10),
    11: (-2.076e-05, -9.827e-07, 0.0),
    12: (1.829e-04, -2.536e-06, 4.266e-08),
    16: (9.436e-05, -4.178e-06, 0.0),
    17: (3.574e-04, 3.691e-06, 0.0),
}


def rows(d7, d9, d17, d21):
    """radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 21."""
    return [
        (38.612, 1.5, (1.8042, 46.5)),
        (17.016, 0.2, (1.52972, 42.7)),
        (12.435, 0.806, None),
        (17.37, 1.3, (1.83481, 42.7)),
        (7.946, 4.755, None),
        (3687.143, 1.3, (1.7725, 49.6)),
        (18.154, d7, None),
        (17.059, 2.685, (1.84666, 23.8)),
        (105.104, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (8.303, 4.667, (1.4971, 81.6)),
        (614.983, 0.158, None),
        (20.363, 3.239, (1.497, 81.6)),
        (-14.892, 2.02, (1.834, 37.3)),
        (11.71, 0.51, None),
        (11.005, 3.273, (1.59891, 65.2)),
        (-21.331, d17, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, 0.62, None),
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d21, None),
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
        if number == 10:
            sm.set_stop()
        if number in ASPHERES:
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=0.0, coefs=[0.0, *ASPHERES[number]]  # starts with r^2
            )
    opm.update_model()
    return opm


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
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
