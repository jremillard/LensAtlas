"""US8379309B2/embodiment-5: zoom lens, 18 elements, 103 to 290.903 mm, f/4.1 to 5.77. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d22, d33
    1: (103.0002, 4.10008, 6.0244, 1.6399, 22.0268, 13.4234, 16.6908, 19.99662),
    2: (173.1132, 5.20084, 3.5079, 52.1654, 5.8466, 12.3236, 10.2861, 21.192583),
    3: (290.9033, 5.77077, 2.0889, 63.717, 4.0101, 11.2572, 1.349, 42.759457),
}


def rows(d5, d8, d13, d22, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.8926, 5.0, (1.48749, 70.4)),  # 1
        (-871.7526, 0.2, None),
        (86.1805, 1.3353, (1.64769, 33.8)),
        (47.0693, 7.0, (1.497, 81.6)),
        (398.9812, d5, None),  # 5
        (43.8632, 0.8452, (1.67003, 47.2)),
        (33.2284, 3.2706, (1.5168, 64.2)),
        (70.7321, d8, None),
        (-250.0599, 0.8018, (1.7552, 27.5)),
        (16.7432, 2.8891, (1.94595, 18)),  # 10
        (97.2583, 0.5664, None),
        (-646.1468, 0.9339, (1.84666, 23.9)),
        (36.7248, d13, None),
        (0.0, 16.8034, None),  # 14: stop
        (33.2862, 2.2854, (1.497, 81.6)),  # 15
        (-557.6932, 0.2, None),
        (0.0, 0.8, (1.72825, 28.3)),
        (26.9212, 4.2684, None),
        (50.3533, 2.6776, (1.5168, 64.2)),
        (-47.9791, 0.2, None),  # 20
        (25.9135, 2.5716, (1.60625, 63.7)),
        (1577.4508, d22, None),
        (152.458, 0.8, (1.91082, 35.2)),
        (22.0431, 1.453, None),
        (-39.8008, 2.7309, (1.75211, 25)),  # 25
        (-11.6792, 0.8, (1.73351, 51.2)),
        (79.1885, 1.7197, None),
        (29.2333, 4.8989, (1.48749, 70.4)),
        (-17.5091, 2.8032, None),
        (-14.9296, 0.8, (1.73351, 51.2)),  # 30
        (-27.0717, 0.2, None),
        (-420.4625, 1.3366, (1.84666, 23.8)),
        (-169.6232, d33, None),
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
