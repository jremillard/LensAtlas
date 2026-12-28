"""US8503093B2/example-3: six-element compact zoom at three positions. RayOptics 0.9.12."""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

D_NM = 587.5618

POSITIONS = [  # focal length, F-number, half field, d4, d10, d12
    (4.11, 2.78, 39.12, 12.279, 3.943, 1.447),
    (8.92, 4.19, 20.26, 4.775, 8.705, 1.628),
    (19.37, 7.27, 9.53, 1.295, 19.542, 2.109),
]

ASPHERES = {  # K, A4 to A10
    3: (4.7302, -4.55676e-04, -8.70426e-05, 5.22458e-06, -1.40954e-07),
    4: (0.0, -7.90538e-04, -4.08518e-05, 2.11308e-06, 8.73038e-09),
    6: (-0.9952, -8.48165e-05, 0.0, 0.0, 0.0),
    7: (-5.6337, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 7.94093e-04, -3.86107e-05, 1.29274e-06, 0.0),
}


def rows(d4, d10, d12):
    """Radius (0 is flat), thickness, glass."""
    return [
        (-52.0251, 0.7, (1.755, 52.34)),
        (4.567, 1.1, None),
        (9.5432, 1.9, (1.6074, 27.0)),
        (139.553, d4, None),
        (0.0, -0.4, None),  # 5, stop
        (4.5356, 1.45, (1.49589, 82.24)),
        (-9.4539, 0.1, None),
        (4.5045, 1.4, (1.83481, 42.73)),
        (20.7499, 0.4, (1.90366, 31.27)),
        (2.7081, d10, None),
        (1000.0, 1.7, (1.53153, 55.95)),
        (-8.3201, d12, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.3, None),
        (0.0, 0.5, (1.5168, 63.88)),
        (0.0, 0.6, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    # Wide-angle aiming: the paraxial one does not find the chief ray at 39 degrees.
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=angle > 30
    )
    osp["wvls"] = WvlSpec([(D_NM, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == 5:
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
for position, (focal, f_number, angle, *spaces) in enumerate(POSITIONS, start=1):
    lens = build(rows(*spaces), focal / f_number, angle)
    out[f"f_{position}"] = lens["analysis_results"]["parax_data"].fod.efl
    # Cut after surface 12, the last with power: the back focus with the plates taken out.
    cut = build(rows(*spaces)[:12], focal / f_number, angle)
    out[f"bf_{position}"] = cut["analysis_results"]["parax_data"].fod.bfl
    fld = lens["optical_spec"]["fov"].fields[1]
    fld.aim_info = trace.aim_chief_ray(lens, fld, D_NM)
    try:
        ray, _, _ = trace.trace_base(lens, [0.0, 0.0], fld, D_NM)
        out[f"ih_{position}"] = abs(float(ray[-1][0][1]))
    except TraceError:  # the chief ray is lost
        out[f"ih_{position}"] = float("nan")
print(json.dumps(out))
