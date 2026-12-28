"""US6987623B2/table-1: zoom lens, 7 elements, 16.212 to 10.962 mm, f/3.57 to 3.55. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d8, d13
    1: (16.212, 3.57, 89.0, 2.0, 51.188665),
    2: (13.121, 3.54, 89.0, 7.011, 43.541958),
    3: (10.962, 3.55, 89.0, 12.188, 38.200383),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.1259e-05, 7.1821e-17, 9.5022e-22, 1.1088e-26),
}  # fmt: skip


def rows(d8, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (71.0, 1.5, (1.804, 46.58)),  # 1
        (15.7944, 11.7234, None),
        (868.2237, 1.5, (1.804, 46.58)),
        (42.0729, 26.9915, None),
        (22.9118, 6.0, (1.5927, 35.3)),  # 5
        (-33.3466, 6.7773, (1.7725, 49.61)),
        (28.7036, 2.0288, None),
        (0.0, d8, None),  # 8: stop
        (26.0111, 9.9565, (1.497, 81.61)),
        (-60.0591, 8.5864, None),  # 10
        (44.5158, 11.0, (1.497, 81.61)),
        (-17.6786, 1.5, (1.84666, 23.78)),
        (-37.3462, d13, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
