"""US12061376B2/example-3: camera lens, 13 elements, 49 mm, f/1.47. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16  # not given in the patent
EPD = 49 / 1.47
HALF_FIELD = 25.6892

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (66.0605, 9.2236, (1.92286, 20.9)),  # 1
    (485.5991, 3.5225, None),
    (-5608.8306, 1.5, (1.5168, 64.2)),
    (24.4639, 16.1084, None),
    (-42.3161, 1.5, (1.58144, 40.9)),  # 5
    (200.323, 3.6265, None),
    (249.4497, 9.0, (1.80755, 40.9)),
    (-75.216, 0.2, None),
    (81.9815, 10.7154, (1.59282, 68.6)),
    (-53.4384, 0.3, None),  # 10
    (114.347, 7.7332, (1.59282, 68.6)),
    (-52.0541, 1.51, (1.85478, 24.8)),
    (41.4126, 6.6853, None),
    (65.4872, 10.0635, (1.8042, 46.5)),
    (-53.8185, 1.0, None),  # 15
    (0.0, 1.5, None),  # 16: stop
    (64.1418, 1.4, (1.71736, 29.5)),
    (29.2025, 19.687, None),
    (147.4207, 5.1, (1.94595, 18)),
    (-72.6539, 2.0, None),  # 20
    (-154.2306, 1.51, (1.56732, 42.8)),
    (45.8027, 9.0554, (1.55032, 75.5)),
    (-55.2867, 6.539, None),
    (-30.7259, 2.0, (1.68822, 31.1)),
    (-215.5886, 13.42, None),  # 25
    (0.0, 2.1, (1.5168, 64.2)),
    (0.0, 1.004816, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 4.04714e-07, 2.58016e-09, 4.51006e-12, -1.10997e-14),
    8: (0.0, 3.8726e-06, 1.87609e-09, 7.45815e-12, -1.12514e-14),
    24: (0.0, 1.32764e-05, 9.38299e-09, -5.0085e-11, 7.82519e-14),
    25: (0.0, 3.61044e-06, 5.93299e-09, -4.07704e-11, 5.45033e-14),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
