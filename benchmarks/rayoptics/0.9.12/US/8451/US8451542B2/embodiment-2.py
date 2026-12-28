"""US8451542B2/embodiment-2: zoom lens, 17 elements, 103 to 290.992 mm, f/4.12 to 5.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d8, d21, d26, d32
    1: (103.0002, 4.12486, 5.9334, 36.4375, 3.2004, 16.4677, 4.7001, 15.54075),
    2: (173.1283, 5.20034, 3.5209, 62.097, 5.5943, 7.1749, 1.0013, 22.021003),
    3: (290.9919, 5.8174, 2.1179, 76.2917, 2.0764, 0.9856, 1.0006, 47.077179),
}


def rows(d5, d8, d21, d26, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.0558, 5.0, (1.48749, 70.4)),  # 1
        (0.0, 0.2, None),
        (76.8409, 1.2939, (1.64769, 33.8)),
        (44.5225, 7.0, (1.497, 81.6)),
        (191.9955, d5, None),  # 5
        (35.8847, 0.8063, (1.60342, 38)),
        (19.6649, 4.3983, (1.5168, 64.2)),
        (360.3518, d8, None),
        (-52.2033, 0.874, (1.72, 42)),
        (19.1323, 0.5928, None),  # 10
        (34.0218, 3.0639, (1.92286, 20.9)),
        (-28.06, 1.0532, None),
        (-24.6845, 0.9064, (1.8503, 32.2)),
        (32.7563, 2.9766, None),
        (0.0, 9.2637, None),  # 15: stop
        (34.5826, 4.4376, (1.497, 81.6)),
        (-26.5292, 0.2, None),
        (33.7002, 0.8, (1.69895, 30)),
        (15.1157, 2.0216, None),
        (17.4485, 4.7132, (1.497, 81.6)),  # 20
        (-47.6197, d21, None),
        (46.024, 0.8, (1.834, 37.3)),
        (17.1421, 1.141, None),
        (-89.1914, 3.6595, (1.72825, 28.3)),
        (-11.3588, 0.8, (1.72916, 54.7)),  # 25
        (50.6463, d26, None),
        (25.5304, 4.6937, (1.5225, 62.2)),
        (-23.1673, 3.466, None),
        (-19.4155, 0.8, (1.91082, 35.2)),
        (-227.3485, 0.2847, None),  # 30
        (47.9358, 2.1423, (1.64769, 33.8)),
        (-270.2505, d32, None),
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
