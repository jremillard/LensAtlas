"""US12663622B2/example-4: zoom lens, 18 elements, 15.598 to 28.847 mm, f/4.14 to 5.75. RayOptics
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
STOP = 9  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d8, d21, d25, d29
    1: (15.5979, 4.14018, 55.1198, 20.7934, 2.8127, 6.8185, 14.3793),
    2: (21.2237, 4.81716, None, 10.4149, 2.1447, 8.3103, 20.7805),
    3: (28.8472, 5.75437, None, 2.948, 1.548, 8.5064, 31.4831),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (0.715825, 1.05161e-05, -3.09736e-07, 2.94723e-09, -1.9365e-11, 6.35702e-14, -8.63961e-17),
    4: (-0.97888, 5.61681e-05, -8.03315e-07, 1.34503e-08, -1.35345e-10, 6.64907e-13, -1.29626e-15),
    18: (0.0, -6.58156e-05, 2.97967e-08, 4.04693e-10, 2.63005e-11, 0.0, 0.0),
    19: (0.0, 1.30499e-06, -1.15348e-07, -2.18299e-09, 5.65877e-12, -4.6406e-14, 0.0),
}  # fmt: skip


def rows(d8, d21, d25, d29):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.7596, 1.5, (1.8042, 46.5)),  # 1
        (16.6063, 4.5479, None),
        (22.9298, 3.4, (1.5338, 55.6)),
        (10.7769, 8.9893, None),
        (-58.95, 1.2, (1.55032, 75.5)),  # 5
        (40.0497, 0.3921, None),
        (27.3244, 5.2686, (1.67179, 32.5)),
        (-75.5643, d8, None),
        (0.0, 1.4, None),  # 9: stop
        (16.9039, 1.5, (1.77468, 49.6)),  # 10
        (7.3698, 0.01, (1.56732, 42.8)),
        (7.3698, 6.2446, (1.70096, 40.5)),
        (-21.2011, 0.666, None),
        (-16.2531, 0.6, (2.001, 29.1)),
        (15.8156, 0.01, (1.56732, 42.8)),  # 15
        (15.8156, 3.3248, (1.497, 81.6)),
        (-62.2472, 0.2, None),
        (53.445, 6.1513, (1.55332, 71.7)),
        (-13.0657, 0.2, None),
        (3820.627, 1.97, (1.80859, 21.2)),  # 20
        (-48.9465, d21, None),
        (85.6704, 3.8848, (1.94595, 18)),
        (-30.0147, 0.01, (1.56732, 42.8)),
        (-30.0147, 0.6, (1.92119, 24)),
        (21.9594, d25, None),  # 25
        (-72.5215, 7.6236, (1.497, 81.6)),
        (-13.4325, 0.01, (1.56732, 42.8)),
        (-13.4325, 1.2, (1.80977, 39.1)),
        (-34.8268, d29, None),
        (0.0, 2.1, (1.5168, 64.2)),  # 30
        (0.0, 1.0, None),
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
