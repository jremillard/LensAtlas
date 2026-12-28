"""US8379309B2/embodiment-4: zoom lens, 17 elements, 102.721 to 290.307 mm, f/4.11 to 5.77.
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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d19, d24, d30
    1: (102.7209, 4.11397, 5.9655, 33.6396, 7.4452, 12.4788, 2.8724, 15.418256),
    2: (174.191, 4.86257, 3.5449, 57.5749, 7.493, 6.156, 1.8996, 27.889131),
    3: (290.307, 5.77082, 2.1271, 83.6685, 2.3486, 1.0408, 1.0732, 42.069792),
}


def rows(d5, d8, d19, d24, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.5144, 4.1018, (1.48749, 70.4)),  # 1
        (0.0, 0.2001, None),
        (85.6357, 1.9007, (1.68893, 31.2)),
        (54.1216, 6.4013, (1.497, 81.6)),
        (300.4957, d5, None),  # 5
        (35.2685, 0.9001, (1.62004, 36.3)),
        (21.4721, 4.2033, (1.48749, 70.4)),
        (0.0, d8, None),
        (-78.3684, 0.8007, (1.7725, 49.6)),
        (29.033, 1.3111, None),  # 10
        (34.4949, 2.3012, (1.94595, 18)),
        (-162.9594, 0.8006, (1.90366, 31.3)),
        (30.0401, 4.2635, None),
        (0.0, 17.1927, None),  # 14: stop
        (51.3922, 2.5001, (1.58913, 61.3)),  # 15
        (-73.3439, 0.1501, None),
        (26.7508, 0.8, (1.84666, 23.8)),
        (14.9886, 5.0238, (1.58913, 61.3)),
        (-87.4347, d19, None),
        (23.2317, 0.8004, (1.7725, 49.6)),  # 20
        (13.1034, 2.0804, None),
        (-50.373, 2.051, (1.84666, 23.8)),
        (-17.7424, 0.8004, (1.7725, 49.6)),
        (32.7327, d24, None),
        (22.4145, 5.1011, (1.5168, 64.2)),  # 25
        (-22.4519, 3.6923, None),
        (-18.2083, 0.8007, (1.91082, 35.2)),
        (-312.6198, 0.15, None),
        (43.5206, 2.3008, (1.84666, 23.8)),
        (-637.0691, d30, None),  # 30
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
