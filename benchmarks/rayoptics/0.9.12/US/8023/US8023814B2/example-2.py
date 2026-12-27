"""US8023814B2/example-2: zoom lens, 18 elements, 14.494 to 135.637 mm, f/4 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d32, d34
    1: (14.4939, 4.00335, 39.9177, 0.6595, 2.6575, 18.4611, 9.4907, 2.803856),
    2: (44.3129, 5.40554, None, 22.4493, 3.094, 8.8422, 27.6049, 2.827296),
    3: (135.6373, 5.99765, None, 41.6494, 6.338, 2.7298, 40.3736, 2.858246),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (-0.86542, 2.71985e-05, -1.27416e-08, -8.47671e-10, 5.59117e-12, -1.03453e-14),
    13: (0.0, -3.92219e-05, 1.79165e-06, -3.13018e-08, 1.39699e-10, 2.24266e-12),
    14: (0.523028, -4.45154e-05, 2.1921e-06, -5.22781e-08, 5.16605e-10, -1.29893e-13),
    16: (0.0, -1.12931e-05, 1.40885e-07, -2.71412e-09, -7.20168e-11, -9.67929e-15),
    17: (0.0, 2.44916e-05, -3.83424e-08, 1.18545e-09, -1.10236e-10, 9.17521e-15),
    22: (0.0000476603, 1.81709e-05, -5.78282e-08, 6.49528e-09, -6.93375e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d32, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.4432, 1.5004, (1.84666, 23.8)),  # 1
        (50.47, 6.9643, (1.497, 81.6)),
        (-847.86, 0.15, None),
        (47.2522, 5.1803, (1.713, 53.9)),
        (145.9949, d5, None),  # 5
        (76.112, 0.1012, (1.51358, 51.6)),
        (53.7865, 1.1, (1.883, 40.8)),
        (11.8972, 6.3122, None),
        (-19.9988, 0.8326, (1.883, 40.8)),
        (-51.2358, 0.8723, None),  # 10
        (31.5593, 3.4114, (1.94595, 18)),
        (-51.4104, d12, None),
        (-19.635, 1.2006, (1.8047, 41)),
        (130.3844, d14, None),
        (0.0, 0.8459, None),  # 15: stop
        (23.6601, 3.0477, (1.6935, 53.2)),
        (-55.5002, 2.5387, None),
        (15.0796, 3.2504, (1.713, 53.9)),
        (-200.1322, 0.8102, (2.00069, 25.5)),
        (15.2606, 1.9123, None),  # 20
        (31.2872, 5.8715, (1.59201, 67)),
        (-20.3828, 0.8991, None),
        (88.6979, 2.9686, (1.80518, 25.5)),
        (-13.7492, 0.8005, (1.83481, 42.7)),
        (16.6547, 2.3552, None),  # 25
        (23.2854, 4.1922, (1.497, 81.6)),
        (-15.0038, 0.8066, (1.83481, 42.7)),
        (-57.7378, 1.3416, None),
        (-14.1698, 0.8228, (1.72916, 54.7)),
        (-26.5968, 0.1424, None),  # 30
        (32.1656, 3.1633, (1.5168, 64.2)),
        (-83.1146, d32, None),
        (0.0, 4.2, (1.5168, 64.2)),
        (0.0, d34, None),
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
