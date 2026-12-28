"""US12174356B2/table-6: zoom lens, 7 elements, 20.01 to 43.65 mm, f/4.6 to 6.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d15
    1: (20.01, 4.6, 31.79, 30.31, 33.77),
    2: (27.0, 5.15, 26.84, 17.03, 39.37),
    3: (43.65, 6.5, 17.38, 2.54, 52.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -2.82744e-05, -4.01528e-07, 4.7013e-09, -1.93064e-11),
    4: (0.0, -3.88075e-05, -4.28587e-07, 4.87774e-09, -2.07859e-11),
    14: (0.0, -4.11964e-05, 6.94293e-07, -5.20928e-08, 1.13182e-09),
    15: (0.0, -8.4943e-06, -1.54892e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.515, 1.0, (1.6779, 55.3)),  # 1
        (13.169, 6.71, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (45.486, 0.4, None),
        (23.627, 2.02, (2.00069, 25.5)),  # 5
        (34.676, d6, None),
        (115.005, 1.73, (1.72916, 54.7)),
        (-48.763, 1.0, None),
        (0.0, 1.5, None),  # 9: stop
        (14.904, 2.63, (1.72916, 54.7)),  # 10
        (-272.635, 1.63, None),
        (-35.401, 0.7, (1.90366, 31.3)),
        (17.894, 4.57, None),
        (-80.549, 2.34, (1.5311, 55.9)),
        (-13.809, d15, None),  # 15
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
