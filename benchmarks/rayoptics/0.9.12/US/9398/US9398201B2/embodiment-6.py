"""US9398201B2/embodiment-6: zoom lens, 18 elements, 14.56 to 211.202 mm, f/3.64 to 5.82. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d28, d30, d32, d34
    1: (14.56, 3.64006, 39.6409, 0.45, 32.119, 1.6, 7.4237, 0.45, 20.80232),
    2: (55.4539, 4.99211, None, 30.568, 8.1117, 5.9123, 7.5518, 11.4913, 20.803109),
    3: (211.2016, 5.8246, None, 59.4364, 1.0, 1.5856, 13.6542, 26.3664, 20.805455),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 5.23312e-05, 9.21158e-08, -4.97643e-10, 4.53955e-12),
    24: (0.0, -1.55941e-05, 0.0, 0.0, 0.0),
    30: (0.0, -2.0463e-05, -8.36585e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d28, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.106, 1.8, (1.72825, 28.3)),  # 1
        (61.7798, 6.8461, (1.437, 95.1)),
        (-325.5328, 0.2, None),
        (61.4978, 3.9367, (1.59282, 68.6)),
        (196.3863, d5, None),  # 5
        (47.4915, 1.0, (1.883, 40.8)),
        (14.7023, 7.3256, None),
        (-32.8741, 0.7, (1.8042, 46.5)),
        (63.1899, 0.2, None),
        (33.0196, 3.5546, (1.94595, 18)),  # 10
        (-58.9666, 2.1273, None),
        (-22.3794, 0.7, (1.90366, 31.3)),
        (-77.3002, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (17.1276, 1.3213, (1.92286, 20.9)),  # 15
        (23.2361, 1.1105, None),
        (135.0537, 0.8, (1.772, 50)),
        (69.7536, 0.2, None),
        (18.8029, 3.7769, (1.48749, 70.4)),
        (-34.7711, 0.2, None),  # 20
        (55.5433, 0.6, (1.80518, 25.5)),
        (11.8161, 2.263, (1.48749, 70.4)),
        (22.1511, 1.4539, None),
        (30.1106, 3.3144, (1.525, 70.3)),
        (-23.7461, 0.6, (1.51742, 52.1)),  # 25
        (-69.4158, 1.4303, None),
        (58.4451, 2.4627, (1.51823, 59)),
        (-25.8181, d28, None),
        (72.4141, 0.7, (1.525, 70.3)),
        (13.8805, d30, None),  # 30
        (-13.5529, 0.7, (1.59282, 68.6)),
        (-19.2053, d32, None),
        (-30.1017, 1.3314, (1.92286, 20.9)),
        (-23.6386, d34, None),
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
