"""US8928798B2/embodiment-7: zoom lens, 28 elements, 8.4 to 714 mm, f/1.91 to 3.7. RayOptics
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
STOP = 30

POSITIONS = {  # focal length, F-number, half field, d10, d17, d26, d29
    1: (8.4, 1.91, 33.22, 1.4, 266.97, 10.09, 4.25),
    2: (330.1, 1.91, 0.95, 177.33, 40.67, 46.93, 17.78),
    3: (714.0, 3.7, 0.44, 185.62, 8.36, 57.48, 31.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (13.9027, 7.68392e-07, 1.71167e-10, -8.6089e-13, 1.633e-15, -9.72113e-19),
    18: (0.0, 1.60228e-08, 7.60053e-11, -5.40627e-14, 4.34759e-17, -1.42366e-20),
    26: (0.0, 1.43148e-06, 2.24732e-10, -2.53688e-13, 3.4334e-16, -9.73784e-20),
}  # fmt: skip


def rows(d10, d17, d26, d29):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (5388.858, 6.0, (1.834, 37.2)),  # 1
        (361.84, 2.0, None),
        (371.231, 22.5, (1.43387, 95.1)),
        (-824.986, 25.0, None),
        (384.524, 22.0, (1.43387, 95.1)),  # 5
        (-840.496, 0.1, None),
        (239.167, 19.3, (1.43387, 95.1)),
        (1353.558, 0.8, None),
        (182.171, 14.2, (1.497, 81.5)),
        (316.904, d10, None),  # 10
        (4437.099, 2.2, (2.0033, 28.3)),
        (48.677, 10.6, None),
        (-48.411, 1.45, (1.816, 46.6)),
        (115.194, 1.44, None),
        (159.497, 6.1, (1.95906, 17.5)),  # 15
        (-81.093, 1.8, (1.6968, 55.5)),
        (1779.699, d17, None),
        (76.48, 12.72, (1.497, 81.5)),
        (-454.515, 0.1, None),
        (127.485, 9.84, (1.497, 81.5)),  # 20
        (-253.156, 0.2, None),
        (163.064, 9.22, (1.497, 81.5)),
        (-170.042, 2.2, (1.84666, 23.8)),
        (453.064, 0.5, None),
        (139.034, 6.08, (1.497, 81.5)),  # 25
        (-241.672, d26, None),
        (684.417, 1.4, (1.883, 40.8)),
        (64.502, 3.83, (1.80518, 25.4)),
        (158.269, d29, None),
        (0.0, 5.0, None),  # 30: stop
        (-44.446, 1.61, (1.883, 40.8)),
        (42.278, 3.97, (1.80809, 22.8)),
        (-76.368, 3.39, None),
        (-55.937, 1.8, (1.883, 40.8)),
        (246.197, 5.95, None),  # 35
        (-107.957, 1.5, (1.72916, 54.7)),
        (88.134, 2.77, (1.80518, 25.4)),
        (576.671, 2.21, None),
        (245.5, 14.2, (1.62041, 60.3)),
        (-208.704, 5.51, None),  # 40
        (106.999, 5.23, (1.51823, 58.9)),
        (-43.267, 0.45, None),
        (-1445.961, 1.5, (1.834, 37.2)),
        (32.572, 5.78, (1.51633, 64.1)),
        (-80.307, 1.15, None),  # 45
        (215.901, 5.52, (1.48749, 70.2)),
        (-32.515, 1.5, (1.834, 37.2)),
        (-58.122, 0.25, None),
        (76.551, 4.34, (1.48749, 70.2)),
        (-120.0, 5.0, None),  # 50
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),
        (0.0, 7.0, None),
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
