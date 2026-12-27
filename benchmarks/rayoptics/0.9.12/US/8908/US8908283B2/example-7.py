"""US8908283B2/example-7: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d16, d21
    1: (18.5, 3.7, 39.05, 32.3, 2.71, 16.54, 38.132566),
    2: (35.3, 5.3, None, 9.65, 8.06, 11.19, 55.356981),
    3: (53.4, 6.1, None, 2.18, 12.3, 6.96, 74.172569),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.5968e-05, 5.3443e-08, -7.4059e-11, 7.6103e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.5513, 1.9, (1.5168, 64.1)),  # 1
        (15.6014, 0.17, (1.55389, 38.1)),
        (13.3, 10.0, None),
        (-248.6179, 1.5, (1.62299, 58.2)),
        (34.6127, 1.1, None),  # 5
        (29.6569, 3.1, (1.78472, 25.7)),
        (74.7181, d7, None),
        (53.9942, 0.9, (1.84666, 23.8)),
        (22.5667, 4.3, (1.51823, 58.9)),
        (-29.594, 0.1, None),  # 10
        (19.0339, 1.8, (1.51823, 58.9)),
        (47.287, d12, None),
        (0.0, 2.9, None),  # 13: stop
        (-43.2107, 2.75, (2.14352, 17.8)),
        (-17.4145, 0.8, (2.0033, 28.3)),  # 15
        (198.6809, d16, None),
        (0.0, 3.2, (1.51742, 52.3)),
        (-24.521, 0.1, None),
        (90.7179, 5.7, (1.497, 81.6)),
        (-16.63, 1.3, (1.85026, 32.4)),  # 20
        (-55.9527, d21, None),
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
