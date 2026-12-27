"""US8325425B2/table-2: zoom lens, 8 elements, 6.119 to 40.029 mm, f/3.24 to 5.67. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.1188, 3.23953, 34.8313, 0.6, 16.561, 2.3036, 5.6914, 0.505894),
    2: (12.9779, 3.96695, None, 4.2068, 4.8693, 3.1689, 8.4528, 0.51789),
    3: (40.0295, 5.67089, None, 17.3105, 1.0, 16.2175, 1.6384, 0.520989),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, 1.61461e-04, -3.32899e-06, 4.44142e-08, -2.25656e-10),
    5: (-2.51025, 1.41935e-03, -1.36992e-05, 1.83402e-07, 1.40309e-09),
    9: (-0.430638, 1.17618e-04, 2.71101e-05, -5.66873e-06, 6.02589e-07),
    14: (0.0, 5.90546e-05, 6.41505e-06, -3.18335e-07, 6.30964e-09),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.20034, 0.8, (1.92286, 20.9)),  # 1
        (16.29755, 3.2, (1.72916, 54.7)),
        (139.186, d3, None),
        (-59.14503, 1.1, (1.85976, 40.6)),
        (5.94383, 1.3925, None),  # 5
        (8.10158, 1.7, (1.94595, 18)),
        (14.57504, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.39479, 2.5, (1.85135, 40.1)),
        (9.9023, 0.4, (1.92286, 20.9)),  # 10
        (3.68214, 0.5, None),
        (10.58272, 1.5, (1.7725, 49.6)),
        (-59.81446, d13, None),
        (14.64296, 1.8, (1.62299, 58.1)),
        (-81.51573, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
