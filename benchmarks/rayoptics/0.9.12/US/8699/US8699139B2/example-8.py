"""US8699139B2/example-8: camera lens, 17 elements, 57.404 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 45000.0
STOP = 19
EPD = 57.404 / 2.5
HALF_FIELD = 19.207

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (150.676, 13.16, (1.5168, 64.2)),  # 1
    (-9365.927, 0.5, None),
    (133.617, 4.675, (1.497, 81.61)),
    (61.897, 22.049, None),
    (-258.22, 3.723, (1.757, 47.73)),  # 5
    (104.445, 10.866, None),
    (-311.434, 4.977, (1.497, 81.61)),
    (169.469, 42.66, None),
    (-352.08, 5.806, (1.6727, 32.17)),
    (143.422, 2.454, None),  # 10
    (155.035, 14.512, (1.744, 44.9)),
    (-117.494, 68.887, None),
    (-88.784, 3.143, (1.51742, 52.16)),
    (227.781, 3.642, None),
    (665.23, 6.319, (1.497, 81.61)),  # 15
    (-130.16, 1.571, None),
    (222.799, 8.682, (1.497, 81.61)),
    (-116.901, 85.598, None),
    (0.0, 3.724, None),  # 19: stop
    (-207.255, 2.657, (1.497, 81.61)),  # 20
    (78.275, 2.104, None),
    (79.598, 6.741, (1.8061, 40.73)),
    (-10349.824, 73.267, None),
    (-60.522, 2.292, (1.883, 40.8)),
    (188.255, 2.701, None),  # 25
    (277.921, 7.612, (1.497, 81.61)),
    (-86.568, 0.2, None),
    (175.504, 11.753, (1.497, 81.61)),
    (-75.308, 0.2, None),
    (323.871, 4.519, (1.8042, 46.49)),  # 30
    (75.015, 3.007, None),
    (84.921, 10.679, (1.497, 81.61)),
    (-260.719, 0.7, None),
    (111.717, 8.276, (1.497, 81.61)),
    (-423.445, 19.078, None),  # 35
    (0.0, 116.5, (1.5168, 64.2)),
    (0.0, 5.0, None),
    (0.0, 3.0, (1.48749, 70.45)),
    (0.0, 0.5, None),
]


def build(angle, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build(HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(build(0.0)).bfl
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(HALF_FIELD))
print(json.dumps(out))
