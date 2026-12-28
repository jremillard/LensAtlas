"""US11906717B2/example-4: zoom lens, 17 elements, 71.75 to 292.993 mm, f/4.1 to 5.85. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d20, d23, d26, d29
    1: (71.7497, 4.10186, 16.9066, 4.0, 26.7423, 6.7865, 2.0, 14.8856, 33.3441, 16.72993),
    2: (149.9985, 5.30852, 8.076, 36.9777, 14.3995, 2.9348, 6.0636, 20.9786, 16.4524, 39.659998),
    3: (292.9931, 5.85256, 4.1596, 65.5719, 2.5, 2.9011, 2.0, 31.8631, 2.0, 59.227389),
}


def rows(d5, d10, d16, d20, d23, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (161.0334, 2.1, (1.8042, 46.5)),  # 1
        (69.0823, 7.4177, (1.437, 95.1)),
        (-539.1255, 0.2, None),
        (62.9753, 6.572, (1.437, 95.1)),
        (1792.9066, d5, None),  # 5
        (171.9237, 1.0, (1.60311, 60.7)),
        (46.2756, 3.7, None),
        (-56.9306, 1.0, (1.437, 95.1)),
        (36.3166, 2.55, (1.84666, 23.8)),
        (56.9531, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (196.551, 3.5, (1.90043, 37.4)),
        (-59.6191, 0.15, None),
        (37.0669, 5.5046, (1.437, 95.1)),
        (-37.0669, 0.9, (2.001, 29.1)),  # 15
        (-679.0348, d16, None),
        (-100.9837, 1.0, (1.7552, 27.5)),
        (290.5212, 6.0702, None),
        (211.4832, 3.0, (1.7725, 49.6)),
        (-49.4827, d20, None),  # 20
        (164.4964, 2.5, (1.84666, 23.8)),
        (-56.2494, 0.8, (1.8042, 46.5)),
        (30.8846, d23, None),
        (68.7718, 7.18, (1.48749, 70.4)),
        (-25.6321, 0.8, (1.84666, 23.8)),  # 25
        (-34.1359, d26, None),
        (-50.7932, 3.7869, (1.85883, 30)),
        (-27.3836, 1.3, (1.72916, 54.7)),
        (125.9056, d29, None),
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
