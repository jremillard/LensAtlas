"""US12366729B2/example-5: telephoto lens, 19 elements, 588.007 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 588.007 / 4.12
HALF_FIELD = 2.09275

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (421.5344, 9.5, (1.5186, 69.89)),  # 1
    (2273.4202, 10.0, None),
    (219.9159, 12.5, (1.433852, 95.25)),
    (1465.6544, 112.6586, None),
    (163.3272, 11.5, (1.433852, 95.25)),  # 5
    (-838.0975, 1.2, None),
    (-821.7653, 2.8, (1.738, 32.26)),
    (356.0157, 20.0, None),
    (106.9038, 8.5, (1.66382, 27.35)),
    (394.1116, 0.3, None),  # 10
    (359.0766, 2.0667, (1.738, 32.26)),
    (66.1994, 7.2, (1.49782, 82.57)),
    (116.1691, 46.938, None),
    (101.0494, 7.0439, (1.59349, 66.99)),
    (529.39, 3.4, None),  # 15
    (213.4123, 5.7514, (1.69895, 30.13)),
    (-792.722, 3.3197, (1.883, 40.66)),
    (81.1324, 24.7327, None),
    (0.0, 2.864, None),  # 19: stop
    (-610.2519, 3.0896, (1.79504, 28.69)),  # 20
    (-102.5924, 1.7, (1.64, 60.2)),
    (103.0186, 2.7072, None),
    (-377.8312, 1.8, (1.755, 52.34)),
    (625.3973, 3.4765, None),
    (117.2113, 2.1894, (1.6727, 32.19)),  # 25
    (205.1647, 43.6025, None),
    (92.0719, 4.6883, (1.6779, 50.67)),
    (-266.4131, 1.7, (1.83481, 42.73)),
    (-358.3293, 16.4849, None),
    (0.0, 1.5, (1.5168, 64.14)),  # 30
    (0.0, 9.9184, None),
    (395.0122, 1.7, (1.72, 43.61)),
    (36.0213, 10.1507, (1.720467, 34.71)),
    (-53.5346, 1.0, None),
    (-51.1252, 1.7, (2.001, 29.12)),  # 35
    (400.0, 69.9789, None),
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
