"""US8699139B2/example-4: telephoto lens, 17 elements, 122.692 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 122.692 / 2.5
HALF_FIELD = 9.255

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (401.263, 9.097, (1.80611, 40.73)),  # 1
    (154.729, 5.126, None),
    (154.947, 24.748, (1.618, 63.39)),
    (-833.999, 6.801, None),
    (186.668, 12.0, (1.48749, 70.44)),  # 5
    (308.062, 112.625, None),
    (256.321, 3.24, (1.497, 81.6)),
    (59.936, 17.391, None),
    (-230.55, 4.091, (1.43875, 94.93)),
    (92.239, 2.549, None),  # 10
    (76.57, 6.003, (1.7859, 43.93)),
    (129.457, 12.734, None),
    (-70.533, 3.0, (1.62588, 35.74)),
    (692.645, 8.145, None),
    (6898.211, 6.396, (1.883, 40.8)),  # 15
    (-97.223, 5.321, None),
    (-83.981, 3.0, (1.56732, 42.84)),
    (303.707, 7.476, None),
    (-217.527, 4.925, (1.834, 37.34)),
    (-136.912, 2.5, None),  # 20
    (174.938, 5.813, (1.834, 37.34)),
    (-297.909, 2.405, None),
    (0.0, 65.629, None),  # 23: stop
    (-105.262, 3.0, (1.7859, 43.93)),
    (144.951, 3.534, None),  # 25
    (306.172, 9.76, (1.43875, 94.93)),
    (-93.064, 0.1, None),
    (102.509, 12.666, (1.497, 81.6)),
    (-187.173, 13.923, None),
    (135.688, 4.5, (1.7859, 43.93)),  # 30
    (71.729, 3.817, None),
    (83.258, 10.0, (1.497, 81.6)),
    (-391.124, 23.979, None),
    (316.178, 10.0, (1.497, 81.6)),
    (-272.344, 23.737, None),  # 35
    (0.0, 116.5, (1.5168, 64.19)),
    (0.0, 5.0, None),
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
