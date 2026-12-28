"""US8199411B2/example-3: 15-element wide-angle zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618

POSITIONS = [  # focal length, half field, d8, d13, d20, d27
    (17.51, 52.0, 22.26, 1.0, 14.53, 41.984388),
    (24.0, 42.0, 11.66, 5.59, 9.95, 49.149638),
    (38.8, 28.75, 1.59, 12.67, 2.87, 67.872597),
]
F_NUMBER = 4.1

ASPHERES = {  # K, then A3 to A10, A11 (none) and A12
    1: (18.79, 0.0, 8.222e-06, 0.0, -1.784e-08, 0.0, 2.418e-11, 0.0, -2.173e-14, 0.0, 1.172e-17),
    2: (-0.202, -2.823e-06, 5.117e-07, -1.385e-06, 7.438e-08, 6.674e-10, -1.955e-10, 0.0, 0.0, 0.0, 0.0),
    3: (-1.17, 5.009e-05, -1.583e-05, 2.001e-07, 3.67e-08, 2.625e-10, -1.999e-10, -1.307e-12,
        2.751e-13, 0.0, 0.0),
    27: (-5.426, 2.057e-05, 6.247e-06, 3.689e-07, -5.252e-09, -1.105e-10, 4.572e-11, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d20, d27):
    """Radius (0 is flat), thickness, glass."""
    return [
        (171.646, 3.5, (1.76684, 46.8)),
        (19.739, 12.5, None),
        (-539.637, 0.25, (1.55389, 38.08)),
        (-163.356, 3.0, (1.88183, 40.58)),
        (60.741, 0.61, None),
        (78.448, 4.82, (1.74736, 44.94)),
        (21.754, 6.58, (1.79075, 26.83)),
        (362.657, d8, None),
        (39.263, 1.25, (1.84767, 24.1)),
        (20.304, 4.64, (1.56733, 49.37)),
        (-156.498, 4.69, None),
        (30.594, 3.06, (1.5134, 65.05)),
        (-150.945, d13, None),
        (0.0, 1.87, None),  # 14, stop
        (455.2, 1.36, (1.86536, 41.18)),
        (31.319, 3.31, None),
        (-21.513, 1.0, (1.62874, 51.57)),
        (-103.94, 0.17, None),
        (117.993, 2.85, (1.84724, 23.93)),
        (-47.729, d20, None),
        (29.259, 7.81, (1.49782, 82.48)),
        (-60.528, 0.13, None),
        (62.727, 1.01, (1.84875, 33.25)),
        (26.012, 11.02, (1.48749, 70.38)),
        (-25.881, 0.2, None),
        (-25.368, 1.3, (1.85026, 32.33)),
        (-71.523, d27, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
            )
    opm.update_model()
    return opm


out = {}
for position, (focal, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / F_NUMBER, angle)
    fod = lens["analysis_results"]["parax_data"].fod
    out[f"f_{position}"] = fod.efl
    out[f"bf_{position}"] = fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    try:
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out[f"ih_{position}"] = abs(float(ray[-1][0][1]))
    except TraceError:  # the chief ray is lost
        out[f"ih_{position}"] = float("nan")
print(json.dumps(out))
