"""US11448893B2/example-1: zoom lens, 20 elements, 14.4 to 27.39 mm, f/2.91 to 2.89. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d11, d18, d20, d21, d27, d36
    1: (14.4, 2.91, 57.5, 32.973, 9.159, 2.0, 2.66, 17.759, 38.10651),
    2: (17.23, 2.89, None, 21.896, 10.341, 5.151, 3.799, 13.867, 40.846589),
    3: (27.39, 2.89, None, 1.3, 14.876, 14.545, 3.225, 1.7, 53.651871),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-1.0246, 7.88053e-07, 3.76444e-09, 1.1647e-12),
    7: (-0.5632, 5.36445e-06, -5.62569e-09, 2.32198e-12),
    36: (0.2602, 8.86603e-06, 3.65812e-09, 0.0),
}  # fmt: skip


def rows(d11, d18, d20, d21, d27, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.0, 3.0, (1.804, 46.6)),  # 1
        (33.5, 10.427, None),
        (51.62844, 2.8, (1.74389, 49.5)),
        (20.67504, 14.0, None),
        (200.0, 1.9, (1.741, 52.7)),  # 5
        (45.64422, 0.2, (1.56093, 36.6)),
        (50.13418, 10.179, None),
        (-75.13583, 2.0, (1.59319, 67.9)),
        (550.33482, 0.2, None),
        (67.70943, 5.778, (1.883, 40.8)),  # 10
        (-402.55306, d11, None),
        (177.49958, 1.15, (1.7725, 49.6)),
        (30.49583, 5.835, (1.48749, 70.4)),
        (-230.74721, 0.2, None),
        (149.51579, 2.03, (1.48749, 70.4)),  # 15
        (3489.2125, 0.2, None),
        (70.18794, 2.622, (1.7725, 49.6)),
        (414.22996, d18, None),
        (263.50107, 3.241, (1.437, 95.1)),
        (-57.92782, d20, None),  # 20
        (0.0, d21, None),  # 21: stop
        (-59.84186, 1.15, (1.59349, 67)),
        (1425.5444, 2.5, None),
        (-91.74637, 1.15, (1.6968, 55.5)),
        (57.64649, 0.239, None),  # 25
        (59.91277, 2.7, (1.902, 25.3)),
        (995.42001, d27, None),
        (30.0, 1.728, (1.741, 52.7)),
        (21.96258, 8.5, (1.49782, 82.5)),
        (-102.29375, 1.365, None),  # 30
        (37.40001, 1.15, (1.816, 46.6)),
        (19.57636, 10.175, (1.55332, 71.7)),
        (-44.35841, 1.026, None),
        (-42.75639, 1.15, (1.90265, 35.7)),
        (42.01112, 6.189, (1.59319, 67.9)),  # 35
        (-50.95836, d36, None),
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
