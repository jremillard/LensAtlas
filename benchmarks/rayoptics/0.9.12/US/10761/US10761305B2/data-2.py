"""US10761305B2/data-2: zoom lens, 13 elements, 9.06 to 42.5 mm, f/1.85 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d18, d21, d23, d25
    1: (9.06, 1.85, 35.52, 0.3, 11.22, 5.52, 3.18, 0.89, 3.76, 4.58),
    2: (19.98, 2.5, 20.96, 7.15, 2.94, 3.36, 1.42, 4.23, 3.24, 10.07),
    3: (42.5, 2.88, 10.52, 15.05, 0.7, 1.2, 1.2, 9.14, 7.74, 7.43),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 7.75867e-06, 1.03138e-06, -3.15169e-08, 5.7378e-10),
    13: (0.0, -4.68525e-05, 1.15717e-07, 0.0, 0.0),
    14: (0.0, 4.23102e-05, 4.09057e-10, 2.49087e-09, -1.77132e-11),
    24: (0.0, -1.40091e-05, 2.07206e-07, -7.68794e-10, 1.07827e-14),
}  # fmt: skip


def rows(d3, d11, d12, d18, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (28.21, 0.8, (1.94595, 18)),  # 1
        (21.256, 3.83, (1.8042, 46.5)),
        (150.202, d3, None),
        (63.578, 0.7, (1.88202, 37.2)),
        (9.748, 4.42, None),  # 5
        (-37.766, 0.4, (1.88202, 37.2)),
        (22.94, 0.1, None),
        (20.324, 1.8, (1.95906, 17.5)),
        (-68.337, 0.91, None),
        (-16.009, 0.4, (1.7725, 49.6)),  # 10
        (-40.867, d11, None),
        (0.0, d12, None),  # 12: stop
        (14.347, 3.82, (1.71505, 54.7)),
        (-31.882, 0.1, None),
        (13.881, 3.03, (1.7725, 49.6)),  # 15
        (-99.86, 0.4, (1.85478, 24.8)),
        (10.916, 3.69, None),
        (0.0, d18, None),
        (28.578, 4.68, (1.59522, 67.7)),
        (-7.281, 0.4, (1.72916, 54.7)),  # 20
        (-21.269, d21, None),
        (-12.81, 0.4, (1.72916, 54.7)),
        (-52.805, d23, None),
        (25.826, 2.18, (1.85135, 40.1)),
        (989.614, d25, None),  # 25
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
