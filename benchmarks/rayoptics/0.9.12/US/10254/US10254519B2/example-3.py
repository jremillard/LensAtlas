"""US10254519B2/example-3: zoom lens, 19 elements, 116.39 to 175.13 mm, f/3.83 to 5.77. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d25, d30, d34
    1: (116.39, 3.83, 10.73, 30.403, 15.509, 38.518007),
    2: (175.13, 5.77, None, 2.199, 3.04, 79.189273),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    26: (-1.2596, -2.88791e-07, 5.11555e-10, 9.51239e-13, -4.65932e-15),
}  # fmt: skip


def rows(d25, d30, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 3.131, (1.7725, 49.62)),  # 1
        (-129.8581, 0.2, None),
        (159.2004, 5.581, (1.603, 65.44)),
        (-50.4624, 1.58, (1.84666, 23.78)),
        (-423.0263, 0.2, None),  # 5
        (55.7159, 3.9, (1.7725, 49.62)),
        (243.5757, 3.0, None),
        (-69.8452, 1.006, (1.603, 65.44)),
        (73.124, 1.682, None),
        (-827.3615, 3.653, (1.84666, 23.78)),  # 10
        (-55.8752, 0.2, None),
        (-201.3067, 1.0, (1.71999, 50.27)),
        (54.7447, 17.552, None),
        (0.0, 7.816, None),  # 14: stop
        (626.2833, 3.492, (1.58913, 61.22)),  # 15
        (-60.5344, 0.225, None),
        (275.4572, 4.538, (1.60311, 60.69)),
        (-36.3111, 1.69, (1.85026, 32.35)),
        (-55.7777, 2.0, None),
        (-79.7866, 1.156, (1.804, 46.6)),  # 20
        (28.1558, 4.209, (1.84666, 23.78)),
        (113.8989, 1.972, None),
        (-73.0265, 3.127, (1.834, 37.18)),
        (-38.5145, 1.0, (1.66446, 35.87)),
        (136.159, d25, None),  # 25
        (58.3764, 5.0, (1.59255, 67.86)),
        (-196.518, 1.638, None),
        (160.7431, 13.067, (1.64, 60.2)),
        (-37.6541, 1.956, (1.84666, 23.78)),
        (-95.8035, d30, None),  # 30
        (-1973.3196, 7.846, (1.84666, 23.78)),
        (-46.2978, 2.03, None),
        (-40.3836, 1.338, (1.801, 34.92)),
        (62.1261, d34, None),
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
