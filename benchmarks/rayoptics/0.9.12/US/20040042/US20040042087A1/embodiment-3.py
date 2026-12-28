"""US20040042087A1/embodiment-3: zoom lens, 16 elements, 52.468 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 52.468 / 2.8
HALF_FIELD = 12.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (144.917, 4.5, (1.84666, 23.78)),  # 1
    (106.988, 0.5, None),
    (97.833, 7.88, (1.497, 81.54)),
    (-1064.379, 0.1, None),
    (125.667, 5.9, (1.48749, 70.23)),  # 5
    (227.31, 12.641, None),
    (54.408, 2.88, (1.84666, 23.78)),
    (42.045, 0.441, None),
    (45.198, 7.583, (1.51633, 64.14)),
    (2046.151, 1.08, None),  # 10
    (-655.523, 2.22, (1.883, 40.76)),
    (33.09, 3.303, None),
    (-67.278, 2.0, (1.48749, 70.23)),
    (31.144, 5.55, (1.84666, 23.78)),
    (-261.694, 2.005, None),  # 15
    (-35.593, 2.0, (1.7725, 49.6)),
    (-971.185, 25.398, None),
    (153.448, 4.12, (1.6968, 55.53)),
    (-80.673, 0.123, None),
    (343.299, 2.66, (1.8061, 40.92)),  # 20
    (50.791, 0.5, None),
    (54.806, 6.5, (1.497, 81.54)),
    (-54.806, 1.0, None),
    (0.0, 1.29, None),  # 24: stop
    (34.94, 6.32, (1.497, 81.54)),  # 25
    (-179.799, 0.928, None),
    (-68.958, 2.62, (1.64769, 33.79)),
    (121.068, 28.111, None),
    (141.931, 5.01, (1.6516, 58.55)),
    (-49.033, 11.765, None),  # 30
    (-28.987, 1.88, (1.83481, 42.72)),
    (-53.512, 30.91, None),
    (0.0, 4.0, (1.51633, 64.14)),
    (0.0, 1.0, None),
]


def build(angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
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


lens = build(HALF_FIELD)
out = {"f": first_order(lens).efl}
out["bf"] = first_order(lens).bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
