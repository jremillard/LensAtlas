"""US8699139B2/example-1: camera lens, 16 elements, 85.352 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 45000.0
STOP = 21
EPD = 85.352 / 2.5
HALF_FIELD = 13.183

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (348.18, 6.796, (1.8061, 40.73)),  # 1
    (133.294, 35.757, None),
    (152.166, 25.303, (1.48749, 70.45)),
    (-313.986, 0.2, None),
    (149.844, 8.497, (1.58913, 61.24)),  # 5
    (295.633, 79.069, None),
    (213.514, 3.545, (1.497, 81.61)),
    (56.325, 15.041, None),
    (-314.856, 2.997, (1.497, 81.61)),
    (48.801, 2.691, None),  # 10
    (51.451, 6.514, (1.8042, 46.49)),
    (105.477, 8.867, None),
    (-78.716, 1.928, (1.6727, 32.17)),
    (147.007, 23.121, None),
    (520.229, 5.016, (1.883, 40.8)),  # 15
    (-134.425, 0.2, None),
    (385.532, 3.198, (1.883, 40.8)),
    (-471.963, 6.04, None),
    (92.46, 2.654, (1.6727, 32.17)),
    (105.093, 5.422, None),  # 20
    (0.0, 59.776, None),  # 21: stop
    (-61.37, 4.278, (1.8042, 46.49)),
    (200.163, 2.795, None),
    (334.73, 8.908, (1.497, 81.61)),
    (-76.012, 0.2, None),  # 25
    (166.588, 10.823, (1.497, 81.61)),
    (-82.86, 0.215, None),
    (222.187, 5.336, (1.883, 40.8)),
    (78.922, 2.936, None),
    (89.154, 9.819, (1.497, 81.61)),  # 30
    (-304.102, 0.745, None),
    (105.484, 9.164, (1.497, 81.61)),
    (-517.689, 19.676, None),
    (0.0, 116.5, (1.5168, 64.2)),
    (0.0, 5.0, None),  # 35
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
