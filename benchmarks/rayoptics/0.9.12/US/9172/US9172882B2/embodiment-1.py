"""US9172882B2/embodiment-1: zoom lens, 25 elements, 1 to 2.7 mm, f/2.9 to 2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 22

POSITIONS = {  # focal length, F-number, half field, d5, d13, d26, d35, d37, d43, d45
    1: (0.9999, 2.90336, 16.8769, 0.029, 0.5667, 0.2769, 0.061, 0.1808, 0.0138, 0.603984),
    2: (1.6429, 2.9327, 10.219, 0.3162, 0.2796, 0.1631, 0.0736, 0.1683, 0.1262, 0.603917),
    3: (2.6995, 2.90504, 6.2154, 0.5812, 0.0146, 0.0142, 0.2223, 0.0196, 0.2753, 0.604619),
}


def rows(d5, d13, d26, d35, d37, d43, d45):
    """Surfaces 1 to 45: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.9767, 0.0971, (1.59349, 67)),  # 1
        (-27.345, 0.0028, None),
        (0.9905, 0.0277, (1.90366, 31.3)),
        (0.7678, 0.1664, (1.437, 95.1)),
        (6.2032, d5, None),  # 5
        (3.7375, 0.0111, (1.8061, 40.7)),
        (0.8847, 0.0242, None),
        (2.0126, 0.0111, (1.90366, 31.3)),
        (0.5209, 0.0001, (1.56732, 42.8)),
        (0.5209, 0.0649, (1.94595, 18)),  # 10
        (1.3166, 0.0518, None),
        (-1.1441, 0.0166, (1.62041, 60.3)),
        (8.494, d13, None),
        (1.4684, 0.061, (2.001, 29.1)),
        (-2.1327, 0.0028, None),  # 15
        (0.565, 0.0114, (1.85, 32.4)),
        (0.4525, 0.0257, None),
        (0.5001, 0.0482, (1.90366, 31.3)),
        (0.7625, 0.0683, None),
        (-9.8003, 0.0111, (1.94595, 18)),  # 20
        (1.1529, 0.0353, None),
        (0.0, 0.0731, None),  # 22: stop
        (-0.4523, 0.0111, (1.80518, 25.5)),
        (3.1533, 0.0115, None),
        (2.4377, 0.0779, (1.8061, 33.3)),  # 25
        (-0.5798, d26, None),
        (6.0042, 0.0139, (1.99585, 27.9)),
        (0.6551, 0.0001, (1.56732, 42.8)),
        (0.6551, 0.0881, (1.59349, 67)),
        (-0.9184, 0.0028, None),  # 30
        (1.2305, 0.0417, (2.001, 29.1)),
        (-34.2288, 0.0293, None),
        (-2.8764, 0.0641, (1.88527, 19.1)),
        (-0.5251, 0.0111, (1.8332, 27.2)),
        (1.2727, d35, None),  # 35
        (0.7585, 0.0555, (1.68051, 49.4)),
        (-11.6397, d37, None),
        (1.874, 0.0111, (1.89021, 26)),
        (0.6679, 0.0401, None),
        (11.5233, 0.0552, (1.64914, 55.2)),  # 40
        (-0.8832, 0.0976, None),
        (-0.8391, 0.0111, (1.59042, 41.9)),
        (1.3107, d43, None),
        (1.1923, 0.0599, (1.94276, 18)),
        (174.0769, d45, None),  # 45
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
