"""US8605365B2/table-13: zoom lens, 8 elements, 2.65 to 7.9 mm, f/1.34 to 2.46. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d8, d17
    1: (2.65, 1.34, 66.5, 12.549, 9.677, 5.842845),
    2: (7.9, 2.46, 21.7, 1.946, 1.431, 14.088892),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.0, -1.074e-04, 2.179e-07, 6.344e-08),
    12: (0.0, 4.7e-04, 1.434e-06, 1.528e-07),
}  # fmt: skip


def rows(d7, d8, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.033, 1.0, (1.804, 46.6)),  # 1
        (9.069, 2.94, None),
        (16.92, 0.9, (1.804, 46.6)),
        (7.01, 4.98, None),
        (-17.008, 0.8, (1.51742, 52.4)),  # 5
        (10.842, 2.71, (1.84666, 23.8)),
        (100.82, d7, None),
        (0.0, d8, None),  # 8: stop
        (9.414, 2.08, (1.618, 63.4)),
        (14.8, 0.1, None),  # 10
        (9.587, 4.13, (1.58636, 60.9)),
        (-55.852, 0.5, None),
        (27.555, 0.8, (1.84666, 23.8)),
        (6.162, 4.55, (1.51742, 52.4)),
        (-13.905, 1.0, None),  # 15
        (0.0, 2.0, (1.51633, 64.1)),
        (0.0, d17, None),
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
