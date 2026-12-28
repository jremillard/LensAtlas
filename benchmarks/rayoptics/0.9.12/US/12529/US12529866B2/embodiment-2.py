"""US12529866B2/embodiment-2: zoom lens, 23 elements, 11 to 440 mm, f/2.1 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d10, d16, d18, d21
    1: (11.0, 2.1, 26.57, 0.48, 3.16, 129.16, 13.52),
    2: (26.08, 2.1, 11.91, 55.12, 4.25, 65.46, 21.5),
    3: (440.0, 4.1, 0.72, 121.91, 3.02, 19.61, 1.79),
}

ASPHERES = {  # surface: K, A4, A6, A8
    18: (60.6641, 1.21406e-06, 1.81961e-09, 1.6018e-12),
}  # fmt: skip


def rows(d10, d16, d18, d21):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (824.902, 3.0, (1.8061, 40.9)),  # 1
        (158.319, 1.21, None),
        (162.063, 14.06, (1.43387, 95.1)),
        (-466.625, 10.91, None),
        (168.657, 9.04, (1.43387, 95.1)),  # 5
        (820.944, 0.2, None),
        (148.539, 12.09, (1.43387, 95.1)),
        (-5912.12, 0.2, None),
        (123.587, 6.47, (1.43387, 95.1)),
        (216.65, d10, None),  # 10
        (86.066, 1.0, (1.8515, 40.8)),
        (24.362, 7.51, None),
        (-48.305, 0.9, (1.816, 46.6)),
        (71.499, 0.7, None),
        (49.278, 6.33, (1.8081, 22.8)),  # 15
        (-55.053, d16, None),
        (-37.373, 1.1, (1.816, 46.6)),
        (-188.072, d18, None),
        (-54.569, 1.3, (1.7725, 49.6)),
        (76.386, 3.58, (1.84666, 23.8)),  # 20
        (-2973.776, d21, None),
        (0.0, 1.0, None),  # 22: stop
        (161.111, 6.57, (1.60738, 56.8)),
        (-69.56, 0.15, None),
        (324.619, 4.43, (1.51823, 58.9)),  # 25
        (-111.651, 0.35, None),
        (51.937, 8.26, (1.48749, 70.2)),
        (-74.253, 1.5, (1.834, 37.2)),
        (455.597, 0.15, None),
        (31.698, 7.46, (1.48749, 70.2)),  # 30
        (929.268, 1.5, (1.883, 40.8)),
        (31.618, 50.0, None),
        (73.343, 5.68, (1.57501, 41.5)),
        (-56.462, 0.2, None),
        (194.336, 1.2, (1.816, 46.6)),  # 35
        (68.964, 3.34, (1.51742, 52.4)),
        (1844.233, 0.2, None),
        (30.899, 6.42, (1.497, 81.5)),
        (-57.977, 1.2, (1.883, 40.8)),
        (36.665, 2.0, None),  # 40
        (81.34, 3.37, (1.51823, 58.9)),
        (-221.688, 3.8, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.5168, 64.2)),
        (0.0, 8.9, None),  # 45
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
