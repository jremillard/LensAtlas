"""US8325424B2/table-5: zoom lens, 8 elements, 4.574 to 21.984 mm, f/3.18 to 5.42. RayOptics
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
    1: (4.5741, 3.17859, 42.9885, 0.5, 14.2364, 2.0453, 4.9347, 0.50353),
    2: (9.4586, 3.86582, None, 6.5541, 6.0247, 5.1834, 5.1654, 0.479864),
    3: (21.984, 5.42033, None, 13.4853, 1.45, 13.2422, 2.5429, 0.485136),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.11021e-05, 5.76903e-08, -1.20097e-09, 7.11123e-12),
    4: (0.0, 2.30985e-04, -2.75552e-06, 1.66601e-08, -7.35706e-11),
    5: (-3.84341, 2.62504e-03, -6.59135e-05, 2.01477e-06, -2.9063e-08),
    9: (-0.334609, -2.42708e-04, -1.34729e-05, 2.29294e-06, 2.49143e-07),
    14: (0.0, -7.38521e-05, 2.41783e-05, -1.21687e-06, 2.41573e-08),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.20045, 0.8, (1.84666, 23.8)),  # 1
        (24.97099, 2.9, (1.72916, 54.7)),
        (-75.266, d3, None),
        (-30.93809, 0.9, (1.85976, 40.6)),
        (5.39301, 1.4891, None),  # 5
        (7.94718, 1.7, (1.94595, 18)),
        (16.31084, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.79974, 2.5, (1.85976, 40.6)),
        (-14.66516, 0.4, (1.84666, 23.8)),  # 10
        (4.21186, 0.6, None),
        (35.77043, 1.7, (1.883, 40.8)),
        (-12.04398, d13, None),
        (217.1811, 1.8, (1.58913, 61.3)),
        (-13.09408, d15, None),  # 15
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
