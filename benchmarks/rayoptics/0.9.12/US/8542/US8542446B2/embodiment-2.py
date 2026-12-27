"""US8542446B2/embodiment-2: zoom lens, 14 elements, 4.45 to 49.084 mm, f/3.44 to 6.16. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.4498, 3.44101, 42.8989, 0.3, 19.1524, 1.6677, 2.7478, 0.487193),
    2: (14.85, 4.73422, None, 8.1432, 6.157, 4.6342, 3.9176, 0.486716),
    3: (49.0837, 6.16062, None, 17.4571, 0.3, 6.6017, 5.2743, 0.455779),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -6.8226e-04, 3.42662e-05, -7.06863e-07, 5.24073e-09, 0.0),
    8: (0.0, -8.55257e-04, -2.08462e-06, 2.57595e-06, -7.8671e-08, 0.0),
    13: (0.0, -7.38915e-04, 6.12372e-06, -7.45037e-06, 7.92758e-07, -5.225e-08),
    14: (0.0, 1.71678e-04, 7.80329e-06, -4.99088e-06, 3.22395e-07, -2.42946e-08),
    24: (0.0, -4.14254e-04, 1.04417e-04, -5.96937e-06, 1.472e-07, -3.27839e-09),
    25: (0.0, -8.5074e-04, 9.56957e-05, -5.15879e-06, 3.50417e-08, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (31.0832, 0.75, (1.84666, 23.8)),  # 1
        (20.5466, 0.01, (1.56732, 42.8)),
        (20.5466, 2.6455, (1.497, 81.6)),
        (152.8588, 0.15, None),
        (24.6383, 1.6628, (1.72916, 54.7)),  # 5
        (107.3048, d6, None),
        (49.1549, 0.5, (1.87702, 37)),
        (5.5424, 3.719, None),
        (-10.6489, 0.3, (1.72916, 54.7)),
        (112.5609, 0.2246, None),  # 10
        (20.7143, 1.2904, (1.94595, 18)),
        (-81.8186, d12, None),
        (5.4368, 1.8713, (1.58332, 59.1)),
        (-22.3622, 0.4026, None),
        (6.5788, 1.4536, (1.497, 81.6)),  # 15
        (46.9102, 0.01, (1.56732, 42.8)),
        (46.9102, 0.3, (1.90366, 31.3)),
        (4.1736, 0.3041, None),
        (7.923, 1.0735, (1.52996, 55.8)),
        (-15.7198, 0.4, None),  # 20
        (0.0, d21, None),  # 21: stop
        (19.4014, 0.5, (1.883, 40.8)),
        (5.5605, d23, None),
        (9.905, 2.2741, (1.52996, 55.8)),
        (-84.4941, 2.2577, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
