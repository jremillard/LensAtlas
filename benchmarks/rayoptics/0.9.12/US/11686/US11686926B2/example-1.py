"""US11686926B2/example-1: telephoto lens, 17 elements, 392 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 392 / 2.88
HALF_FIELD = 3.1225

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1200.3702, 5.0, (1.5168, 63.88)),  # 1
    (1199.7895, 1.0, None),
    (250.7159, 16.414, (1.43385, 95.25)),
    (-766.9715, 45.0, None),
    (158.9944, 18.72, (1.43385, 95.25)),  # 5
    (-400.0, 2.261, None),
    (-377.2918, 6.0, (1.61266, 44.46)),
    (461.797, 95.451, None),
    (70.0576, 4.0, (1.795, 45.31)),
    (47.5719, 11.944, (1.49782, 82.57)),  # 10
    (1223.8482, 13.847, None),
    (-546.4128, 2.5, (1.8061, 40.97)),
    (76.7318, 6.996, None),
    (-241.8168, 4.5, (1.6594, 26.87)),
    (-56.6228, 2.5, (1.48749, 70.32)),  # 15
    (234.8099, 33.495, None),
    (0.0, 5.1, None),  # 17: stop
    (95.5702, 6.0, (1.755, 52.33)),
    (-75.3662, 1.8, (1.80809, 22.74)),
    (-757.8081, 4.5, None),  # 20
    (279.8087, 4.7, (1.74971, 24.66)),
    (-82.7607, 1.8, (1.59319, 67.9)),
    (50.0447, 3.39, None),
    (-226.0744, 1.8, (1.83481, 42.73)),
    (105.6328, 4.25, None),  # 25
    (0.0, 0.25, None),
    (105.0729, 3.7, (1.6968, 55.52)),
    (-158.4684, 0.1, None),
    (92.2518, 4.0, (1.72047, 34.71)),
    (-129.1724, 1.8, (1.92119, 23.96)),  # 30
    (404.5216, 7.5, None),
    (0.0, 1.5, (1.5168, 63.88)),
    (0.0, 74.503211, None),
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
