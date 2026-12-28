"""US8488253B2/embodiment-3: zoom lens, 27 elements, 30 to 240 mm, f/2.8 to 2.82. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d18, d26, d29, d52
    1: (30.0, 2.8, 27.4, 0.7, 95.35, 11.12, 44.860166),
    2: (60.0, 2.8, 14.53, 43.3, 43.12, 20.74, 44.868781),
    3: (90.0, 2.8, 9.8, 61.5, 21.48, 24.19, 44.849496),
    4: (120.0, 2.8, 7.38, 72.16, 10.61, 24.39, 44.851932),
    5: (240.0, 2.82, 3.71, 91.46, 4.11, 11.6, 44.784049),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-1.89696, 4.04225e-09, 5.2373e-13, 8.64765e-16, -2.63688e-19, 2.72307e-23),
    19: (68.7039, 2.43632e-07, -6.9032e-10, 6.83337e-13, -2.58097e-15, 1.85224e-18),
}  # fmt: skip


def rows(d18, d26, d29, d52):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-6789.5, 10.5, (1.60311, 60.6)),  # 1
        (-343.71, 14.71, None),
        (-266.492, 3.3, (1.6968, 55.5)),
        (162.714, 1.08, None),
        (142.133, 8.5, (1.80809, 22.8)),  # 5
        (291.958, 13.88, None),
        (-211.816, 3.2, (1.7725, 49.6)),
        (815.467, 1.1, None),
        (208.91, 19.0, (1.60311, 60.6)),
        (-174.951, 0.2, None),  # 10
        (217.741, 3.1, (1.84666, 23.8)),
        (112.077, 2.32, None),
        (133.853, 14.64, (1.43387, 95.1)),
        (-707.405, 5.0, None),
        (161.107, 9.76, (1.43387, 95.1)),  # 15
        (-22208.83, 0.2, None),
        (106.014, 10.19, (1.497, 81.5)),
        (512.264, d18, None),
        (227.378, 1.5, (1.7725, 49.6)),
        (29.039, 11.27, None),  # 20
        (-49.662, 1.2, (1.618, 63.3)),
        (139.946, 0.15, None),
        (62.79, 8.2, (1.72047, 34.7)),
        (-48.295, 1.07, None),
        (-38.287, 1.2, (1.618, 63.3)),  # 25
        (-220.222, d26, None),
        (-74.007, 1.5, (1.755, 52.3)),
        (377.371, 3.5, (1.92286, 18.9)),
        (-570.601, d29, None),
        (0.0, 1.8, None),  # 30: stop
        (177.912, 6.2, (1.618, 63.3)),
        (-82.278, 0.2, None),
        (194.41, 4.5, (1.60311, 60.6)),
        (-172.682, 0.2, None),
        (98.865, 7.5, (1.48749, 70.2)),  # 35
        (-68.09, 1.5, (2.00069, 25.5)),
        (189.781, 0.2, None),
        (43.49, 7.5, (1.58913, 61.1)),
        (-2545.279, 22.85, None),
        (-236.294, 1.0, (1.883, 40.8)),  # 40
        (40.169, 5.0, (1.92286, 18.9)),
        (6060.276, 12.05, None),
        (-42.798, 1.0, (1.883, 40.8)),
        (47.57, 3.85, None),
        (60.216, 6.41, (1.51633, 64.1)),  # 45
        (-58.866, 2.43, None),
        (116.213, 5.61, (1.48749, 70.2)),
        (-61.471, 6.77, None),
        (81.277, 5.08, (1.48749, 70.2)),
        (-87.099, 2.63, None),  # 50
        (-46.195, 1.3, (1.80518, 25.4)),
        (-101.262, d52, None),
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
