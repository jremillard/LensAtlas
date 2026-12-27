"""US12461350B2/example-8: zoom lens, 16 elements, 18.453 to 102.585 mm, f/3.65 to 5.68. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d24, d29
    1: (18.453, 3.649, 40.0795, 1.925, 24.941, 2.033, 10.413, 38.265731),
    2: (35.174, 4.387, None, 16.252, 13.455, 4.953, 7.494, 48.473858),
    3: (102.585, 5.676, None, 41.483, 3.243, 8.771, 3.675, 64.108873),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (81.273, 4.41e-06, -3.56e-08, 1.04e-10, -2.46e-13),
}  # fmt: skip


def rows(d5, d14, d20, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (123.0748, 1.8, (1.80518, 25.43)),  # 1
        (58.263, 6.65, (1.60311, 60.68)),
        (1138.2722, 0.1, None),
        (59.8952, 4.4, (1.66106, 56.09)),
        (263.2417, d5, None),  # 5
        (161.2961, 0.2, (1.55389, 38.09)),
        (135.3684, 1.2, (1.8061, 40.94)),
        (14.0958, 6.05, None),
        (-74.9323, 1.0, (1.8061, 40.94)),
        (28.3988, 0.85, None),  # 10
        (23.8014, 5.5, (1.84666, 23.78)),
        (-38.653, 0.2, None),
        (-33.8807, 1.0, (1.8061, 40.94)),
        (94.5735, d14, None),
        (0.0, 0.4, None),  # 15: stop
        (31.0087, 1.2, (1.7552, 27.51)),
        (15.8999, 4.4, (1.49782, 82.56)),
        (-53.0423, 0.1, None),
        (28.4992, 2.5, (1.618, 63.38)),
        (-146.771, d20, None),  # 20
        (-57.7504, 0.8, (1.72916, 54.66)),
        (13.04, 2.4, (1.85026, 32.35)),
        (35.6734, 3.4, None),
        (0.0, d24, None),
        (-262.4339, 3.5, (1.5168, 64.12)),  # 25
        (-22.7054, 0.4, None),
        (51.9563, 6.7, (1.48749, 70.45)),
        (-16.7199, 1.2, (1.85026, 32.35)),
        (-68.5435, d29, None),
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
