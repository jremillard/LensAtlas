"""US8908283B2/example-8: zoom lens, 12 elements, 18.5 to 53.4 mm, f/3.7 to 5.9. RayOptics 0.9.12.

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
    1: (18.5, 3.7, 39.0, 32.95, 2.5, 16.46, 38.341239),
    2: (35.2, 5.0, None, 10.3, 7.85, 11.1, 54.452898),
    3: (53.4, 5.9, None, 2.83, 12.08, 6.87, 72.53535),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1.0, 2.4776e-05, 7.6999e-08, -1.4364e-10, 9.056e-13),
}  # fmt: skip


def rows(d7, d12, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.1562, 1.9, (1.5168, 64.1)),  # 1
        (15.5, 0.17, (1.55389, 38.1)),
        (13.3, 10.0, None),
        (-183.9004, 1.5, (1.62299, 58.2)),
        (53.4327, 1.1, None),  # 5
        (29.8607, 3.1, (2.0017, 20.7)),
        (44.5512, d7, None),
        (34.0508, 0.9, (1.84666, 23.8)),
        (18.0131, 4.2, (1.51823, 58.9)),
        (-30.6255, 0.1, None),  # 10
        (19.8978, 1.9, (1.51823, 58.9)),
        (40.4509, d12, None),
        (0.0, 2.9, None),  # 13: stop
        (-36.2369, 2.75, (1.85026, 32.4)),
        (-10.7239, 0.8, (1.804, 46.6)),  # 15
        (96.3187, d16, None),
        (0.0, 3.2, (1.51823, 58.9)),
        (-24.2955, 0.1, None),
        (138.8999, 5.2, (1.48749, 70.5)),
        (-16.5664, 1.3, (1.85026, 32.4)),  # 20
        (-42.2488, d21, None),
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
