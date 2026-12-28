"""US8699139B2/example-12: camera lens, 17 elements, 57.444 mm, f/2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 45000.0
STOP = 23
EPD = 57.444 / 2.5
HALF_FIELD = 19.194

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (187.363, 10.5, (1.691, 54.69)),  # 1
    (1279.766, 0.3, None),
    (126.854, 5.2, (1.497, 81.6)),
    (70.611, 17.099, None),
    (1107.913, 4.3, (1.497, 81.6)),  # 5
    (83.366, 14.23, None),
    (-298.63, 3.8, (1.6727, 32.17)),
    (198.143, 20.127, None),
    (-258.316, 4.8, (1.5927, 35.44)),
    (149.477, 32.875, None),  # 10
    (489.465, 10.0, (1.7433, 49.22)),
    (-140.748, 38.524, None),
    (-82.749, 3.8, (1.6485, 53.03)),
    (217.607, 4.495, None),
    (2449.065, 8.5, (1.59282, 68.62)),  # 15
    (-114.83, 0.3, None),
    (174.93, 14.0, (1.497, 81.6)),
    (-105.016, 95.627, None),
    (-490.329, 3.0, (1.497, 81.6)),
    (77.468, 3.879, None),  # 20
    (81.645, 10.269, (1.702, 40.19)),
    (1660.162, 7.692, None),
    (0.0, 77.19, None),  # 23: stop
    (-69.095, 3.5, (1.883, 40.76)),
    (247.45, 3.101, None),  # 25
    (319.118, 8.962, (1.497, 81.6)),
    (-85.363, 0.3, None),
    (180.166, 10.499, (1.497, 81.6)),
    (-99.06, 0.3, None),
    (165.607, 3.2, (1.883, 40.76)),  # 30
    (73.996, 3.126, None),
    (81.117, 9.59, (1.497, 81.6)),
    (-868.939, 0.7, None),
    (128.202, 8.021, (1.497, 81.6)),
    (-348.482, 18.735, None),  # 35
    (0.0, 116.5, (1.5168, 64.19)),
    (0.0, 5.5, None),
    (0.0, 3.0, (1.48749, 70.44)),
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
