"""US8432618B2/embodiment-6: zoom lens, 11 elements, 4.752 to 82.796 mm, f/2.92 to 4.73. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d17, d20, d22
    1: (4.7524, 2.92211, 38.7987, 0.6, 28.3436, 5.6902, 5.6395, 0.930947),
    2: (30.0086, 3.79007, None, 21.504, 4.4919, 6.6609, 13.4015, 0.910535),
    3: (82.7959, 4.7272, None, 29.6351, 2.1, 20.9512, 3.3997, 0.910767),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 7.89832e-05, -3.03781e-07, -5.85454e-09, 3.96602e-11),
    7: (0.0, 5.79983e-05, -1.94402e-06, 2.07079e-07, -4.5243e-09),
    15: (0.0, -5.26852e-04, -1.26992e-05, -6.9098e-07, 4.33611e-09),
    18: (0.0, -9.06513e-06, 1.64133e-06, -2.22798e-08, 0.0),
}  # fmt: skip


def rows(d5, d11, d17, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.65528, 1.15, (1.84666, 23.8)),  # 1
        (33.98422, 5.331, (1.497, 81.6)),
        (-415.8793, 0.15, None),
        (29.08477, 3.4, (1.72916, 54.7)),
        (70.97887, d5, None),  # 5
        (191.1603, 1.4, (1.8047, 41)),
        (7.39397, 4.0, None),
        (-31.80553, 0.8, (1.7725, 49.6)),
        (14.06302, 0.8557, None),
        (14.7353, 2.1, (1.92286, 20.9)),  # 10
        (284.213, d11, None),
        (0.0, 1.2, None),  # 12: stop
        (6.37055, 2.0, (1.497, 81.6)),
        (95.78405, 2.6, None),
        (13.84957, 1.7, (1.85135, 40.1)),  # 15
        (-10.30116, 0.45, (1.90366, 31.3)),
        (9.5805, d17, None),
        (16.54933, 2.9, (1.60602, 57.4)),
        (-12.79538, 0.55, (1.68893, 31.2)),
        (-54.32977, d20, None),  # 20
        (0.0, 0.9, (1.51633, 64)),
        (0.0, d22, None),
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
