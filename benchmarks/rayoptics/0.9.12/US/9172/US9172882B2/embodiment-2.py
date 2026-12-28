"""US9172882B2/embodiment-2: zoom lens, 25 elements, 1 to 2.7 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d11, d25, d34, d36, d40, d42
    1: (1.0001, 2.90615, 16.8803, 0.0137, 0.2232, 0.1685, 0.0549, 0.2038, 0.0371, 0.604399),
    2: (1.6436, 2.90711, 10.1861, 0.6274, 0.0764, 0.0908, 0.0728, 0.1921, 0.1326, 0.604732),
    3: (2.6997, 2.91261, 6.2045, 1.1342, 0.0138, 0.0137, 0.2065, 0.0434, 0.2842, 0.604759),
}


def rows(d5, d11, d25, d34, d36, d40, d42):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.8867, 0.0277, (1.90366, 31.3)),  # 1
        (1.4762, 0.1183, (1.497, 81.6)),
        (-24.4762, 0.0028, None),
        (1.8894, 0.069, (1.497, 81.6)),
        (5.9417, d5, None),  # 5
        (1.3046, 0.0112, (1.59669, 65.5)),
        (0.5001, 0.0861, None),
        (-0.7231, 0.0116, (1.64013, 32.6)),
        (0.628, 0.0576, (1.94595, 18)),
        (2.6574, 0.0416, None),  # 10
        (0.0, d11, None),  # 11: stop
        (1.3834, 0.0111, (1.98339, 24.5)),
        (0.5034, 0.0001, (1.56732, 42.8)),
        (0.5034, 0.11, (1.82918, 35.6)),
        (-1.2564, 0.0055, None),  # 15
        (0.474, 0.1044, (1.78164, 26.2)),
        (-1.4779, 0.0001, (1.56732, 42.8)),
        (-1.4779, 0.0425, (1.81011, 24.2)),
        (0.4222, 0.098, None),
        (-0.4285, 0.0111, (1.84566, 23.8)),  # 20
        (66.8848, 0.0134, None),
        (1.6552, 0.0412, (1.76565, 22.3)),
        (-11.2521, 0.0048, None),
        (31.5101, 0.063, (1.85345, 22.6)),
        (-0.7232, d25, None),  # 25
        (-21.8779, 0.0139, (1.97287, 22.3)),
        (0.5815, 0.0001, (1.56732, 42.8)),
        (0.5815, 0.1122, (1.497, 81.6)),
        (-0.6363, 0.0028, None),
        (1.1103, 0.0539, (1.90069, 32.3)),  # 30
        (-4.6364, 0.0226, None),
        (-3.8491, 0.04, (1.94595, 18)),
        (-1.245, 0.0111, (1.72342, 38)),
        (0.8526, d34, None),
        (0.6197, 0.0638, (1.713, 53.9)),  # 35
        (4.8427, d36, None),
        (-2.0034, 0.0402, (1.77051, 24.8)),
        (-1.0171, 0.003, None),
        (-1.8066, 0.0119, (1.82597, 35.7)),
        (0.6179, d40, None),  # 40
        (1.1378, 0.0767, (1.75862, 25)),
        (-6.2717, d42, None),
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
