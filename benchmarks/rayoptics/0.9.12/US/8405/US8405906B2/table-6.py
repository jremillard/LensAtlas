"""US8405906B2/table-6: camera lens, 19 elements, 71.4 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 71.4 / 2.91
HALF_FIELD = 17.065

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (227.5832, 2.0, (1.85026, 32.35)),  # 1
    (84.5495, 10.0, (1.49782, 82.52)),
    (3639.4392, 0.1, None),
    (103.9494, 8.0, (1.49782, 82.52)),
    (-7215.7012, 0.1, None),  # 5
    (81.2067, 8.0, (1.603001, 65.46)),
    (754.5704, 2.0, None),
    (263.9907, 2.2, (1.834807, 42.72)),
    (33.5991, 7.937, None),
    (-75.6559, 2.0, (1.48749, 70.41)),  # 10
    (40.2193, 6.0, (1.84666, 23.78)),
    (441.9323, 4.468, None),
    (-46.1911, 2.2, (1.618, 63.37)),
    (-442.6275, 27.831, None),
    (-1661.3596, 4.5, (1.834807, 42.72)),  # 15
    (-91.5486, 0.1, None),
    (128.628, 7.5, (1.49782, 82.52)),
    (-60.0631, 2.0, (1.85026, 32.35)),
    (-163.2706, 21.949, None),
    (0.0, 1.0, None),  # 20: stop
    (45.0978, 2.0, (1.84666, 23.78)),
    (29.5011, 10.0, (1.61772, 49.78)),
    (1494.5462, 25.0, None),
    (-174.6589, 5.0, (1.84666, 23.78)),
    (-29.3273, 2.0, (1.7495, 35.04)),  # 25
    (50.5294, 5.0, None),
    (104.6269, 2.0, (1.816, 46.62)),
    (37.1401, 8.0, (1.49782, 82.52)),
    (-84.556, 3.777, None),
    (40.8781, 8.0, (1.48749, 70.41)),  # 30
    (-282.5154, 10.0, None),
    (-55.4388, 2.0, (1.816, 46.62)),
    (-112.8659, 48.51741, None),
]

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
opm.update_model()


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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
