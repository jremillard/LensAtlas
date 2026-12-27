"""US8000025B2/table-26: zoom lens, 11 elements, 4.605 to 52.497 mm, f/3.42 to 5.64. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (4.6049, 3.42225, 40.901, 0.3, 18.1817, 5.7814, 2.5, 0.932147),
    2: (14.9993, 4.69287, None, 9.7009, 6.0382, 4.2306, 9.0943, 0.898624),
    3: (52.4971, 5.64395, None, 21.5121, 1.0, 12.6513, 5.2933, 0.900697),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (0.0, 6.17753e-06, -1.49369e-09, -8.29862e-11, 4.82705e-13, 0.0),
    14: (-2.06747, -1.16941e-03, -2.34186e-04, -6.87246e-08, -2.18647e-06, 0.0),
    18: (0.0, -3.08123e-04, 6.64049e-05, -9.04968e-06, 6.32666e-07, -1.69826e-08),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.7446, 0.75, (1.80518, 25.5)),  # 1
        (14.4253, 0.01, (1.56732, 42.8)),
        (14.4253, 4.5806, (1.58842, 61.4)),
        (0.0, d4, None),
        (51.4568, 0.4, (1.90366, 31.3)),  # 5
        (5.5627, 3.1272, None),
        (-25.0776, 0.4, (1.72916, 54.7)),
        (14.2715, 0.1666, None),
        (10.681, 1.5534, (1.94595, 18)),
        (75.9334, d10, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (4.018, 2.4433, (1.48749, 70.4)),
        (-21.0943, 0.2, None),
        (6.142, 1.2353, (1.68398, 31.2)),
        (-42.7056, 0.01, (1.56732, 42.8)),  # 15
        (-42.7056, 0.4, (2.00069, 25.5)),
        (4.558, d17, None),
        (10.1212, 1.3166, (1.525, 70.3)),
        (21.5183, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
