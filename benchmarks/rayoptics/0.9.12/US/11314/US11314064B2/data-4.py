"""US11314064B2/data-4: zoom lens, 18 elements, 24.72 to 102 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d22, d27, d29, d32
    1: (24.72, 4.12, 41.19, 0.8, 26.96, 7.9, 6.2, 6.51, 18.51),
    2: (53.96, 4.12, 21.85, 23.06, 12.42, 4.36, 3.16, 9.93, 32.77),
    3: (102.0, 4.12, 11.98, 41.96, 2.4, 3.25, 1.5, 11.69, 43.74),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    19: (0.0, 8.46983e-07, -2.67211e-09, 2.35466e-10, -2.95314e-12, 1.05704e-14),
    27: (0.0, 2.1503e-05, -1.26345e-08, 1.98666e-10, -1.31987e-12, 3.82284e-15),
    32: (0.0, -2.40648e-05, -1.36335e-09, -6.57029e-11, 1.11094e-13, -4.19164e-16),
}  # fmt: skip


def rows(d5, d12, d22, d27, d29, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (180.824, 2.1, (1.80809, 22.8)),  # 1
        (85.891, 5.95, (1.7725, 49.6)),
        (376.338, 0.15, None),
        (57.75, 5.66, (1.72916, 54.7)),
        (121.459, d5, None),  # 5
        (107.116, 1.35, (1.883, 40.8)),
        (18.976, 9.66, None),
        (-74.468, 1.3, (1.53775, 74.7)),
        (22.631, 4.3, (1.85478, 24.8)),
        (52.54, 2.08, None),  # 10
        (61.952, 2.28, (1.883, 40.8)),
        (205.264, d12, None),
        (0.0, 0.4, None),  # 13: stop
        (63.944, 2.58, (1.883, 40.8)),
        (242.963, 0.15, None),  # 15
        (32.864, 5.51, (1.497, 81.5)),
        (-26.177, 1.4, (1.95375, 32.3)),
        (-152.899, 1.26, None),
        (-254.605, 1.2, (1.76802, 49.2)),
        (65.0, 0.0, None),  # 20
        (65.0, 1.63, (1.76182, 26.5)),
        (336.267, d22, None),
        (35.515, 5.72, (1.497, 81.5)),
        (-32.768, 0.15, None),
        (92.018, 3.02, (1.497, 81.5)),  # 25
        (-47.866, 1.2, (1.854, 40.4)),
        (-69.489, d27, None),
        (39.516, 0.88, (1.95375, 32.3)),
        (19.94, d29, None),
        (32.993, 4.92, (1.69895, 30.1)),  # 30
        (112.565, 1.7, (1.55332, 71.7)),
        (21.166, d32, None),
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
