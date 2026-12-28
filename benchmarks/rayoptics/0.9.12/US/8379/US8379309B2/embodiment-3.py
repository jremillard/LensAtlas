"""US8379309B2/embodiment-3: zoom lens, 17 elements, 102.999 to 284.988 mm, f/4.52 to 6.62.
RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d14, d19, d24, d30
    1: (102.9992, 4.51811, 5.9843, 25.1652, 7.8005, 13.4144, 14.4775, 5.268, 16.961548),
    2: (171.3306, 5.20034, 3.5778, 58.0953, 5.7174, 12.834, 7.3193, 1.1791, 24.282638),
    3: (284.9883, 6.61857, 2.1658, 73.1492, 1.9466, 11.7692, 1.3583, 0.9977, 49.698433),
}


def rows(d5, d8, d14, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.0427, 5.0, (1.55115, 49.5)),  # 1
        (0.0, 0.2, None),
        (70.8144, 1.3162, (1.76182, 26.6)),
        (45.5174, 7.0, (1.497, 81.6)),
        (163.7637, d5, None),  # 5
        (36.6559, 0.8, (1.60717, 40.4)),
        (21.1034, 3.5472, (1.497, 81.6)),
        (343.5221, d8, None),
        (-66.0794, 0.8, (1.713, 53.9)),
        (19.7614, 0.2669, None),  # 10
        (26.0822, 2.019, (1.94595, 18)),
        (199.1393, 1.4569, (1.898, 34)),
        (25.6254, 4.613, None),
        (0.0, d14, None),  # 14: stop
        (50.3207, 3.7315, (1.497, 81.6)),  # 15
        (-29.1755, 2.2846, None),
        (27.8869, 1.0986, (1.68893, 31.1)),
        (13.9234, 5.0268, (1.497, 81.6)),
        (-111.4376, d19, None),
        (64.7115, 1.2428, (1.8528, 39)),  # 20
        (18.0173, 1.8253, None),
        (-69.0596, 2.8545, (1.74077, 27.8)),
        (-10.6744, 0.8, (1.726, 53.4)),
        (54.9611, d24, None),
        (22.9511, 5.4664, (1.51835, 60.4)),  # 25
        (-18.939, 2.648, None),
        (-16.6395, 0.8, (1.91082, 35.2)),
        (-62.6776, 0.2, None),
        (71.3533, 5.6235, (1.7433, 49.2)),
        (2108.1149, d30, None),  # 30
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
