"""US9250423B2/embodiment-2: zoom lens, 12 elements, 45.4 to 143.999 mm, f/4.16 to 5.59. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d16, d18
    1: (45.3998, 4.16074, 13.3746, 3.497, 17.494, 2.1312, 8.068),
    2: (80.8547, 5.29334, 7.4975, 16.5038, 6.6305, 4.1244, 16.9379),
    3: (143.9986, 5.58761, 4.2325, 41.5857, 0.6676, 1.6441, 25.3811),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (0.0, 1.24416e-05, 5.59677e-08, -1.41124e-09, 9.68825e-12),
    16: (0.0, 2.75014e-05, -7.51585e-07, 2.88021e-08, -3.88866e-10),
}  # fmt: skip


def rows(d3, d8, d16, d18):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (49.5711, 1.1, (1.8061, 33.3)),  # 1
        (33.3163, 4.2095, (1.5168, 64.2)),
        (-271.9877, d3, None),
        (-146.8185, 0.7, (1.8061, 33.3)),
        (16.2603, 2.341, (1.94595, 18)),  # 5
        (55.8991, 1.2176, None),
        (-49.0162, 0.7, (1.72825, 28.3)),
        (85.0665, d8, None),
        (21.2453, 3.1937, (1.80998, 40.9)),
        (-79.7556, 0.2, None),  # 10
        (14.211, 3.5327, (1.72916, 54.7)),
        (-146.4471, 1.4467, (2.001, 29.1)),
        (11.1223, 3.7113, None),
        (0.0, 5.1014, None),  # 14: stop
        (17.5338, 2.703, (1.5176, 63.5)),  # 15
        (-72.2488, d16, None),
        (111.2571, 0.6, (1.834, 37.3)),
        (16.8514, d18, None),
        (-40.9281, 0.7, (1.48749, 70.4)),
        (-521.6362, 4.5933, None),  # 20
        (-132.8657, 2.5156, (1.84666, 23.8)),
        (-29.6711, 22.0563, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
