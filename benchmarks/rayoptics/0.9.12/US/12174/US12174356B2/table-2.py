"""US12174356B2/table-2: zoom lens, 7 elements, 18.53 to 43.65 mm, f/4.56 to 6.5. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d13, d15
    1: (18.53, 4.56, 33.78, 28.48, 1.53, 8.52, 28.48),
    2: (30.0, 5.48, 24.48, 10.86, 1.64, 8.41, 38.21),
    3: (43.65, 6.5, 17.38, 1.48, 2.28, 7.77, 47.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.41463e-04, 7.66013e-07, -1.2719e-09, -1.10963e-11),
    4: (0.0, -1.69055e-04, 8.63631e-07, -2.53183e-09, -7.27576e-12),
    14: (0.0, -9.44164e-06, 5.54551e-07, -1.94972e-08, 2.35602e-10),
    15: (0.0, 3.12388e-05, 2.318e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d11, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.941, 1.0, (1.63854, 55.4)),  # 1
        (12.045, 7.49, None),
        (-1000.0, 1.7, (1.5311, 55.9)),
        (33.26, 0.4, None),
        (46.469, 1.94, (1.84666, 23.8)),  # 5
        (174.749, d6, None),
        (139.916, 1.73, (1.6968, 55.5)),
        (-44.483, 1.0, None),
        (0.0, 1.5, None),  # 9: stop
        (16.314, 2.57, (1.7725, 49.6)),  # 10
        (156.41, d11, None),
        (-384.505, 0.7, (1.84666, 23.8)),
        (20.582, d13, None),
        (-312.236, 2.08, (1.5311, 55.9)),
        (-28.811, d15, None),  # 15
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
