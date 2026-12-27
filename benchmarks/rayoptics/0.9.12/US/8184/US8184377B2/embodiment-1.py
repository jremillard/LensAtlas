"""US8184377B2/embodiment-1: high-ratio zoom lens at four positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d20, d22
    1: (5.15, 2.87, 37.9, 0.78, 31.79, 10.87, 2.59, 5.68, 9.15),
    2: (8.68, 3.56, 24.9, 6.37, 22.02, 4.78, 4.26, 6.01, 11.5),
    3: (26.98, 4.75, 8.16, 31.22, 10.64, 1.08, 6.26, 4.38, 19.92),
    4: (137.95, 5.76, 1.6, 57.27, 2.46, 0.8, 8.71, 18.2, 9.7),
}


def rows(d5, d11, d12, d18, d20, d22):
    """Radius (0 is flat), thickness, glass, then K and A4 to A8."""
    return [
        (121.799, 1.6, (1.8061, 33.3)),
        (49.556, 4.62, (1.497, 81.5)),
        (-194.668, 0.18, None),
        (42.248, 3.0, (1.60311, 60.6)),
        (133.383, d5, None),
        (84.974, 1.0, (1.883, 40.8)),
        (8.369, 4.26, None),
        (-24.608, 0.7, (1.7725, 49.6)),
        (58.741, 0.22, None),
        (18.926, 2.07, (1.94595, 18.0)),
        (102.403, d11, None),
        (0.0, d12, None),
        (10.353, 2.8, (1.58313, 59.4), 0.551145, -1.38948e-04, -8.42963e-07, -1.89369e-08),
        (-109.462, 2.9, None, -10.0023, 4.54336e-05, 0, 0),
        (23.498, 0.7, (1.84666, 23.9)),
        (9.54, 0.66, None),
        (18.598, 1.97, (1.48749, 70.2)),
        (-25.104, d18, None),
        (782.644, 0.7, (1.48749, 70.2)),
        (24.65, d20, None),
        (17.657, 1.65, (1.48749, 70.2)),
        (-1178.697, d22, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
    for i, (radius, thickness, glass, *shape) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if i == 12:
            sm.set_stop()
        if shape:
            conic, *terms = shape
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius, cc=conic, coefs=[0.0, *terms]  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (f, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), f / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # Cut after surface 22, the last with power: its back focus in air.
    out[f"bf_{position}"] = first_order(build(rows(*spaces)[:22], f / f_number, angle)).bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
