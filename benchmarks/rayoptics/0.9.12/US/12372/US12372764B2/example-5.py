"""US12372764B2/example-5: zoom lens, 11 elements, 250 to 600 mm, f/7.63 to 11.33. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d15, d18, d20
    1: (250.0, 7.63, 4.95, 65.81, 78.31, 10.19, 20.0, 10.0, 70.11),
    2: (416.21, 9.8, 2.98, 83.22, 42.49, 7.87, 10.35, 14.43, 113.47),
    3: (600.0, 11.33, 2.07, 102.6, 2.62, 5.28, 1.0, 17.98, 161.73),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -1.26376e-05, -1.19115e-08, 2.37456e-10, -3.2547e-12, 1.12982e-14),
    15: (0.0, -3.00508e-06, -9.30388e-09, 2.40835e-10, -3.30499e-12, 1.15799e-14),
}  # fmt: skip


def rows(d5, d8, d13, d15, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.922, 6.75, (1.59349, 67)),  # 1
        (271.327, 0.15, None),
        (125.88, 1.9, (1.78885, 48.6)),
        (55.716, 8.5, (1.43875, 94.7)),
        (1162.628, d5, None),  # 5
        (-677.896, 1.0, (1.804, 46.5)),
        (25.832, 2.85, (1.8061, 33.3)),
        (100.072, d8, None),
        (0.0, 0.6, None),  # 9: stop
        (27.834, 3.38, (1.497, 81.5)),  # 10
        (164.466, 3.11, None),
        (-115.909, 1.3, (2.0509, 26.9)),
        (282.269, d13, None),
        (328.394, 4.0, (1.5311, 55.9)),
        (-36.741, d15, None),  # 15
        (475.166, 2.17, (1.64769, 33.8)),
        (-39.03, 0.95, (1.618, 63.4)),
        (36.189, d18, None),
        (-66.132, 1.5, (1.497, 81.5)),
        (-278.665, d20, None),  # 20
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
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


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
