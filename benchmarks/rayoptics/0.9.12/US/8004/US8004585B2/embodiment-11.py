"""US8004585B2/embodiment-11: zoom lens, 15 elements, 14.402 to 43.976 mm, f/3.61 to 5.62.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d25
    1: (14.4015, 3.60574, 40.4525, 1.1532, 3.4367, 14.1454, 17.566007),
    2: (25.165, 4.61537, None, 11.2057, 3.1363, 7.3388, 25.566552),
    3: (43.976, 5.61571, None, 22.2817, 3.8367, 2.6, 35.567755),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    22: (2.91946, -1.15818e-04, -3.30944e-07, -5.69984e-10, -9.08042e-11),
}  # fmt: skip


def rows(d4, d10, d12, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (54.6707, 1.2, (1.84666, 23.8)),  # 1
        (29.7364, 0.01, (1.56732, 42.8)),
        (29.7364, 5.6985, (1.8042, 46.5)),
        (366.8385, d4, None),
        (47.7619, 0.7, (1.883, 40.8)),  # 5
        (9.8064, 4.4227, None),
        (-66.6827, 0.7, (1.8042, 46.5)),
        (26.9971, 0.15, None),
        (16.9362, 3.0429, (1.84666, 23.8)),
        (-71.1062, d10, None),  # 10
        (-21.7062, 0.8, (1.8042, 46.5)),
        (-77.4844, d12, None),
        (0.0, 0.8, None),  # 13: stop
        (-641.2228, 1.478, (1.8042, 46.5)),
        (-37.8506, 0.15, None),  # 15
        (15.4941, 2.7994, (1.7433, 49.2)),
        (-23.0858, 0.01, (1.56732, 42.8)),
        (-23.0858, 3.3007, (1.80518, 25.5)),
        (48.9539, 4.7537, None),
        (209.6631, 0.8, (1.5168, 64.2)),  # 20
        (35.6814, 5.0607, None),
        (16.9391, 5.6078, (1.51443, 63.3)),
        (-8.6384, 0.01, (1.56732, 42.8)),
        (-8.6384, 0.8, (1.7433, 49.2)),
        (-56.3988, d25, None),  # 25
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
