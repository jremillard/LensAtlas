"""US8699139B2/example-10: camera lens, 17 elements, 57.358 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 57.358 / 2.5
HALF_FIELD = 19.221

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (191.085, 10.5, (1.691, 54.69)),  # 1
    (2115.024, 0.3, None),
    (165.921, 5.2, (1.497, 81.6)),
    (75.783, 14.271, None),
    (368.96, 4.3, (1.497, 81.6)),  # 5
    (77.859, 16.064, None),
    (-197.703, 3.8, (1.6727, 32.17)),
    (659.318, 20.008, None),
    (-180.154, 4.8, (1.5927, 35.44)),
    (136.161, 33.553, None),  # 10
    (511.352, 10.0, (1.7433, 49.22)),
    (-134.803, 33.968, None),
    (-83.38, 3.8, (1.6485, 53.03)),
    (218.058, 4.626, None),
    (4477.803, 8.5, (1.59282, 68.62)),  # 15
    (-114.444, 0.3, None),
    (172.742, 14.0, (1.497, 81.6)),
    (-105.505, 95.621, None),
    (-499.023, 3.0, (1.497, 81.6)),
    (76.826, 4.808, None),  # 20
    (81.545, 8.042, (1.702, 40.19)),
    (1626.794, 5.868, None),
    (0.0, 79.443, None),  # 23: stop
    (-67.603, 3.5, (1.883, 40.76)),
    (271.928, 3.078, None),  # 25
    (365.371, 9.022, (1.497, 81.6)),
    (-82.183, 0.3, None),
    (182.702, 10.624, (1.497, 81.6)),
    (-98.167, 0.3, None),
    (177.255, 3.2, (1.883, 40.76)),  # 30
    (75.829, 3.101, None),
    (83.45, 9.748, (1.497, 81.6)),
    (-579.13, 0.7, None),
    (130.467, 7.855, (1.497, 81.6)),
    (-370.385, 18.59, None),  # 35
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
