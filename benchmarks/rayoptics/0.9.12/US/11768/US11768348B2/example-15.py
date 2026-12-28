"""US11768348B2/example-15: zoom lens, 22 elements, 40 to 120 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d16, d24, d29
    1: (40.0, 2.8, 21.24, 1.5, 29.08, 10.0),
    2: (76.0, 2.8, 11.56, 23.29, 16.52, 0.78),
    3: (120.0, 2.8, 7.38, 31.88, 1.5, 7.2),
}


def rows(d16, d24, d29):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-658.82797, 2.5, (1.696797, 55.53)),  # 1
        (64.49827, 5.53338, (1.761821, 26.52)),
        (114.88822, 4.1127, None),
        (-529.58804, 2.5, (2.0033, 28.27)),
        (335.18776, 2.5, None),  # 5
        (155.28809, 3.0, (1.805181, 25.42)),
        (68.01964, 9.69736, (1.58913, 61.14)),
        (-229.09667, 13.83526, None),
        (79.26444, 2.85, (1.75, 35)),
        (77.33014, 1.57847, None),  # 10
        (104.57459, 9.04891, (1.496999, 81.54)),
        (-134.10375, 0.19, None),
        (100.62765, 5.68359, (1.496999, 81.54)),
        (1010.24105, 0.19, None),
        (60.11331, 5.59697, (1.48749, 70.23)),  # 15
        (133.60172, d16, None),
        (130.4137, 1.425, (1.772499, 49.6)),
        (25.43428, 5.05115, None),
        (-80.71243, 1.33, (1.58913, 61.14)),
        (71.33862, 1.14, None),  # 20
        (39.71282, 4.7946, (1.84666, 23.78)),
        (-492.15038, 2.38984, None),
        (-44.09832, 1.235, (1.729157, 54.68)),
        (204.53054, d24, None),
        (160.20766, 1.2, (1.834, 37.16)),  # 25
        (59.69764, 5.35002, (1.496999, 81.54)),
        (-81.72927, 0.2, None),
        (109.57425, 3.45438, (1.651597, 58.55)),
        (-330.86043, d29, None),
        (0.0, 2.78138, None),  # 30: stop
        (26.64024, 9.64842, (1.58913, 61.14)),
        (1086.14206, 10.0, None),
        (-52.54393, 4.08354, (1.90366, 31.34)),
        (-21.55847, 1.03762, (1.738, 32.26)),
        (24.78539, 4.43317, None),  # 35
        (46.15269, 6.62073, (1.496999, 81.54)),
        (-23.0, 1.49239, None),
        (-18.34882, 1.03762, (1.772499, 49.6)),
        (-45.28514, 3.863, None),
        (503.02067, 7.91264, (1.58913, 61.14)),  # 40
        (-41.39046, 43.92, None),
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
