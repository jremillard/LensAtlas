"""US7643224B2/example-3: zoom lens at four positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (5.1, 6.01, 38.96, 0.3, 9.19, 1.77, 7.43),
    2: (17.01, 7.95, 11.715, 7.51, 3.97, 8.11, 6.88),
    3: (25.99, 8.76, 7.865, 9.29, 2.26, 10.74, 5.85),
    4: (48.56, 11.0, 4.695, 11.21, 0.3, 15.36, 0.07),
}


def rows(d3, d8, d13, d15):
    """Radius (0 is flat), thickness, glass, then K and A4 to A10."""
    return [
        (16.468, 0.6, (1.94595, 17.98)),
        (11.669, 4.0, (1.7725, 49.6)),
        (-298.514, d3, None, 0.0, 2.79166e-05, -9.61223e-08, 0, 0),
        (-35.694, 0.5, (1.83481, 42.71), 0.0, 6.02597e-04, -3.67937e-05, 9.10591e-07, -7.79624e-09),
        (5.25, 1.5, None, 0.0, 6.24667e-04, 6.02647e-05, -2.20783e-06, -1.71665e-08),
        (41.185, 0.5, (1.7725, 49.6), 0.0, 9.3386e-04, 3.93633e-05, 0, 0),
        (6.7, 1.6, (1.94595, 17.98)),
        (21.527, d8, None),
        (0.0, 0.3, None),
        (4.099, 2.05, (1.497, 81.54), 0.0, -2.4442e-03, -1.76979e-05, -3.796e-06, -7.36605e-08),
        (-10.634, 0.1, None, 0.0, 1.9865e-04, -4.57669e-05, 2.54073e-06, -2.62988e-08),
        (4.996, 0.4, (2.0017, 20.64)),
        (3.471, d13, None),
        (-10.082, 1.6, (1.7432, 49.34), 0.0, 1.16049e-03, -2.06578e-05, 0, 0),
        (-5.932, d15, None, 0.0, 1.54681e-03, -7.3355e-07, 0, 0),
        (0.0, 0.3, (1.54771, 62.84)),
        (0.0, 0.3, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
        if i == 9:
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
    # Cut after surface 15, the last with power: its back focus in air.
    out[f"bf_{position}"] = first_order(build(rows(*spaces)[:15], f / f_number, angle)).bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out["ih_1"] = abs(float(ray[-1][0][1]))
print(json.dumps(out))
