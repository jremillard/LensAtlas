"""US8964304B2/example-6: seven-element zoom at four positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = {  # focal length, F-number, half field, d3, d7, d12, d14
    1: (5.13, 3.5, 37.76, 1.34, 19.84, 5.96, 4.48),
    2: (8.9, 4.01, 24.58, 4.48, 10.32, 5.86, 7.07),
    3: (26.79, 5.09, 8.25, 17.49, 2.03, 7.44, 11.04),
    4: (49.41, 5.7, 4.46, 24.62, 0.4, 15.66, 6.05),
}

ASPHERES = {  # K, A3, A4, A5, A6, A8, A10, A12
    3: (5.45871, 0.0, 6.38273e-07, 0.0, 1.74801e-09, 0.0, 0.0, 0.0),
    4: (0.0, 0.0, 0.0, 0.0, 1.3514e-06, 8.36127e-10, 0.0, 0.0),
    5: (-0.50547, -3.87527e-05, -7.27741e-05, -2.11132e-07, 3.73182e-06, -2.45799e-07, 1.76529e-08, -3.51746e-10),
    7: (-0.0469102, 0.0, 1.74746e-05, 0.0, -5.42923e-09, -1.60151e-08, 0.0, 0.0),
    8: (-1.18954, 0.0, -7.91658e-06, 0.0, 6.32232e-06, 8.48089e-09, -1.47795e-06, 0.0),
    9: (0.0, 0.0, -2.93614e-04, 0.0, 5.36578e-05, -1.59915e-05, 0.0, 0.0),
    13: (0.718687, 0.0, -2.42564e-04, 0.0, 1.56748e-05, -1.10692e-06, 6.15634e-08, -1.35784e-09),
    14: (0.0, 0.0, -2.29158e-04, 0.0, 5.37351e-06, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d12, d14):
    """radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 16."""
    return [
        (28.262, 0.7, (1.84666, 23.9)),
        (16.844, 3.06, (1.804, 46.6)),
        (150.087, d3, None),
        (-40.484, 0.7, (1.864, 40.6)),
        (5.803, 1.83, None),
        (9.178, 1.31, (2.10205, 16.8)),
        (14.454, d7, None),
        (5.513, 1.16, (1.6779, 54.9)),
        (-46.36, 0.6, None),
        (0.0, 0.6, None),  # 10: stop
        (5.534, 0.5, (2.10205, 16.8)),
        (3.764, d12, None),
        (15.809, 1.35, (1.6935, 53.2)),
        (-422.956, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.51, None),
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
            conic, a3, a4, a5, a6, a8, a10, a12 = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius, cc=conic,  # coefficients start with r^1
                coefs=[0.0, 0.0, a3, a4, a5, a6, 0.0, a8, 0.0, a10, 0.0, a12],
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # Without the plate after surface 14, the paraxial focus is the back focus in air.
    out[f"bf_{position}"] = first_order(build(rows(*spaces)[:14], focal / f_number, angle)).bfl
    if position == 1:
        fld = lens["optical_spec"]["fov"].fields[1]
        fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        # The aiming can fail without an error: then the ray misses the center of the stop (surface 10).
        aimed = abs(float(ray[10][0][1])) < 1e-3
        out["ih_1"] = abs(float(ray[-1][0][1])) if aimed else float("nan")
print(json.dumps(out))
