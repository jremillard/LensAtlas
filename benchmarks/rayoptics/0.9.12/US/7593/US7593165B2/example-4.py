"""US7593165B2/example-4: twelve-element zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d5, d11, d18, d20, d24
    (5.045, 3.319, 38.679, 0.5, 22.5268, 2.0, 2.9553, 1.200269),
    (17.458, 4.418, 12.349, 12.9192, 9.262, 4.0756, 6.1853, 1.200811),
    (58.728, 5.0, 3.743, 22.5453, 0.8366, 5.8458, 6.9681, 1.202986),
]

ASPHERES = {  # K, A4, A6, A8, A10
    19: (0.0, -3.1598e-03, 2.1518e-04, -9.6653e-06, 4.5571e-07),
    20: (0.0, -3.5151e-03, 2.1234e-04, -1.3183e-05, 5.0721e-07),
    21: (0.0, 1.1121e-03, 2.1813e-05, -7.5652e-07, 1.8315e-08),
    22: (0.0, 1.0148e-03, 2.0422e-05, -2.0878e-07, 1.953e-08),
}


def rows(d5, d11, d18, d20, d24):
    """Radius (0 is flat), thickness, (index, Abbe number); surfaces 1 to 24."""
    return [
        (49.581, 1.5, (1.84666, 23.78)),
        (24.866, 4.8, (1.48749, 70.45)),
        (372.943, 0.1, None),
        (25.063, 3.4, (1.8042, 46.49)),
        (86.853, d5, None),
        (73.579, 0.9, (1.7725, 49.65)),
        (8.015, 4.0, None),
        (-30.295, 0.7, (1.6968, 55.48)),
        (10.019, 1.4, None),
        (12.047, 1.9, (1.92286, 20.88)),
        (26.718, d11, None),
        (31.858, 1.4, (1.8042, 46.49)),
        (-25.745, 0.25, None),
        (0.0, 0.87, None),  # 14, stop
        (9.234, 2.4, (1.58913, 61.24)),
        (-8.979, 2.5, (1.8061, 40.73)),
        (5.524, 3.7, (1.56883, 56.04)),
        (-10.018, d18, None),
        (14.947, 0.8, (1.607, 27.1)),
        (4.428, d20, None),
        (23.664, 3.6, (1.53048, 55.72)),
        (-10.717, 2.464, None),
        (0.0, 1.1, (1.5168, 64.2)),
        (0.0, d24, None),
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
        if number == 14:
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
