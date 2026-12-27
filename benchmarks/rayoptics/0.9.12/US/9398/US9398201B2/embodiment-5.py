"""US9398201B2/embodiment-5: zoom lens, 18 elements, 14.56 to 211.201 mm, f/3.64 to 5.82. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d28, d30, d32, d34
    1: (14.5601, 3.64048, 39.8202, 0.45, 31.076, 1.6, 7.169, 0.45, 17.784748),
    2: (55.4438, 4.99258, None, 28.5592, 7.601, 6.1696, 7.3746, 12.8088, 17.785748),
    3: (211.2007, 5.82476, None, 59.7883, 1.0, 1.5951, 13.8411, 24.5691, 17.787979),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 5.4642e-05, 1.05384e-07, -1.66369e-10, 1.85982e-12),
    24: (0.0, -3.00831e-05, 0.0, 0.0, 0.0),
    30: (0.0, -2.19909e-05, -1.24526e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d28, d30, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.7133, 1.8, (1.72825, 28.3)),  # 1
        (60.3694, 6.3554, (1.437, 95.1)),
        (-345.3317, 0.2, None),
        (62.1027, 3.8432, (1.59282, 68.6)),
        (198.4293, d5, None),  # 5
        (51.1493, 1.0, (1.883, 40.8)),
        (14.4405, 6.5535, None),
        (-32.8964, 0.7, (1.8042, 46.5)),
        (76.0885, 0.2, None),
        (33.5834, 3.2267, (1.94595, 18)),  # 10
        (-61.9735, 1.3326, None),
        (-23.4006, 0.7, (1.90366, 31.3)),
        (-80.2244, d13, None),
        (0.0, 1.5, None),  # 14: stop
        (15.2288, 1.3798, (1.92286, 20.9)),  # 15
        (20.9517, 0.8564, None),
        (56.7113, 0.8, (1.80998, 40.9)),
        (37.5542, 0.2, None),
        (18.0838, 3.361, (1.48749, 70.4)),
        (-38.7872, 0.2, None),  # 20
        (42.1823, 0.6, (1.80518, 25.5)),
        (11.1593, 2.0106, (1.48749, 70.4)),
        (19.2332, 1.7134, None),
        (22.5914, 4.0772, (1.525, 70.3)),
        (-15.1717, 0.6, (1.56732, 42.8)),  # 25
        (-34.6135, 1.5961, None),
        (-345.1213, 1.6609, (1.51823, 59)),
        (-25.1014, d28, None),
        (62.694, 0.7, (1.525, 70.3)),
        (12.4396, d30, None),  # 30
        (-14.2685, 0.7, (1.59282, 68.6)),
        (-26.4062, d32, None),
        (-103.2479, 2.6156, (1.69895, 30)),
        (-29.1787, d34, None),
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
