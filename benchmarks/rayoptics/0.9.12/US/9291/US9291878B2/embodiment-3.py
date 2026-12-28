"""US9291878B2/embodiment-3: camera lens, 14 elements, 41.65 mm, f/1.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 41.65 / 1.24
HALF_FIELD = 14.7082

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (76.9668, 4.7625, (2.001, 29.1)),  # 1
    (-290.7305, 0.2, None),
    (32.2785, 4.0478, (1.883, 40.8)),
    (41.467, 2.7005, None),
    (894.6902, 1.0, (1.6727, 32.2)),  # 5
    (24.8858, 6.3655, None),
    (0.0, 4.8735, None),  # 7: stop
    (-24.3216, 1.0, (1.76182, 26.6)),
    (239.0976, 6.5092, (1.7725, 49.6)),
    (-26.8385, 1.3534, None),  # 10
    (-22.9479, 1.0, (1.7552, 27.5)),
    (-62.9382, 4.5963, (2.001, 29.1)),
    (-29.8302, 0.3, None),
    (40.7956, 5.3255, (1.7725, 49.5)),
    (-446.8495, 1.7998, None),  # 15
    (143.5616, 1.0, (1.7495, 35)),
    (27.3081, 7.7138, None),
    (28.1145, 2.3541, (1.7725, 49.6)),
    (35.5098, 3.1143, None),
    (29.6193, 3.9836, (1.62262, 58.2)),  # 20
    (495.2475, 0.8, None),
    (42.4051, 1.3337, (1.61293, 37)),
    (20.5442, 3.5857, None),
    (53.3904, 4.9531, (1.91082, 35.2)),
    (-37.7765, 1.0084, (1.68893, 31.2)),  # 25
    (109.7238, 15.1191, None),
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (0.0, -9.65376e-07, 6.71575e-09, -1.3364e-10, 1.24173e-12, -6.02517e-15, 1.46685e-17, -1.41585e-20),
    20: (0.0, -2.62182e-06, 1.20313e-09, -1.20966e-10, 1.83438e-12, -1.45822e-14, 5.71708e-17, -8.81636e-20),
}  # fmt: skip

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
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
