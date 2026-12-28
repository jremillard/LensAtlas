"""US12405455B2/example-5: zoom lens, 27 elements, 16 to 71.93 mm, f/2.99 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d18, d25, d28, d33
    1: (16.0, 2.99, 44.18, 1.0, 29.7, 2.74, 7.77),
    2: (33.31, 3.0, 25.03, 17.78, 7.9, 5.44, 10.08),
    3: (71.93, 3.0, 12.2, 30.19, 2.0, 1.24, 7.77),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.616535, 9.53347e-08, 2.0029e-11, -3.07226e-15),
    9: (-809.015, 7.34432e-07, 1.86751e-10, -1.44173e-13),
    19: (-19351.7, 8.47692e-06, -7.51813e-09, 2.17579e-11),
}  # fmt: skip


def rows(d18, d25, d28, d33):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.953, 2.8, (1.7725, 49.6)),  # 1
        (42.025, 21.29, None),
        (68.913, 2.2, (1.7725, 49.6)),
        (44.989, 20.1, None),
        (353.478, 2.2, (1.7725, 49.6)),  # 5
        (102.861, 4.67, (1.92286, 18.9)),
        (143.293, 10.0, None),
        (143.296, 8.54, (1.497, 81.5)),
        (-660.058, 10.16, None),
        (126.072, 12.33, (1.618, 63.3)),  # 10
        (-89.566, 2.02, None),
        (-385.544, 2.0, (1.80518, 25.4)),
        (67.762, 3.01, (1.497, 81.5)),
        (66.178, 4.38, None),
        (93.903, 10.0, (1.59522, 67.7)),  # 15
        (-116.798, 0.2, None),
        (79.466, 7.23, (1.73, 49)),
        (-204.448, d18, None),
        (1243.24, 1.3, (1.7725, 49.6)),
        (23.783, 10.0, None),  # 20
        (-42.047, 0.9, (1.7725, 49.6)),
        (29.864, 4.04, (1.84666, 23.8)),
        (-71.594, 2.91, None),
        (-18.875, 0.9, (1.801, 35)),
        (-26.589, d25, None),  # 25
        (-33.939, 0.9, (1.72916, 54.7)),
        (54.755, 2.93, (1.84666, 23.8)),
        (1294.668, d28, None),
        (0.0, 1.85, None),  # 29: stop
        (700.247, 4.17, (1.816, 46.6)),  # 30
        (-56.385, 0.2, None),
        (320.448, 3.94, (1.51742, 52.4)),
        (-53.596, d33, None),
        (53.543, 8.45, (1.48749, 70.2)),
        (-35.854, 1.2, (2.00069, 25.5)),  # 35
        (-224.787, 0.2, None),
        (28.978, 3.77, (1.53172, 48.8)),
        (35.232, 20.7, None),
        (265.405, 6.25, (1.51823, 58.9)),
        (-64.862, 14.34, None),  # 40
        (109.038, 8.83, (1.497, 81.5)),
        (-21.348, 0.85, (1.95375, 32.3)),
        (-120.445, 2.16, None),
        (1741.197, 6.19, (1.92286, 18.9)),
        (-34.707, 0.85, (2.001, 29.1)),  # 45
        (100.346, 1.04, None),
        (49.126, 6.84, (1.497, 81.5)),
        (-56.043, 39.96, None),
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
