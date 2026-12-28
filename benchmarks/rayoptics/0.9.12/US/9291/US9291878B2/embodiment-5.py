"""US9291878B2/embodiment-5: camera lens, 14 elements, 41.651 mm, f/1.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 41.651 / 1.28
HALF_FIELD = 14.7073

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (77.5508, 5.7078, (2.00069, 25.5)),  # 1
    (-407.4695, 0.4, None),
    (23.7493, 4.0893, (1.91082, 35.2)),
    (26.6173, 3.1943, None),
    (104.0316, 0.85, (1.71736, 29.5)),  # 5
    (21.7306, 6.8715, None),
    (-41.7509, 0.85, (1.74077, 27.8)),
    (32.1161, 6.081, (1.72916, 54.7)),
    (-44.9242, 2.1267, None),
    (-23.7707, 1.1332, (1.738, 32.3)),  # 10
    (555.7835, 5.7337, (1.91082, 35.2)),
    (-32.9039, 0.7, None),
    (0.0, 1.2, None),  # 13: stop
    (35.5272, 4.857, (1.7701, 49.7)),
    (-251.6466, 1.6489, None),  # 15
    (357.6009, 0.8, (1.64769, 33.8)),
    (24.441, 7.2205, None),
    (21.8767, 2.3888, (1.497, 81.6)),
    (26.4049, 2.4748, None),
    (31.6608, 3.28, (1.7701, 49.7)),  # 20
    (350.8878, 0.6781, None),
    (41.3662, 1.0176, (1.58144, 40.9)),
    (19.2335, 3.2914, None),
    (48.259, 4.9831, (1.91082, 35.2)),
    (-29.5653, 0.9, (1.72047, 34.7)),  # 25
    (125.0004, 14.8222, None),
    (0.0, 4.2, (1.5168, 64.2)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    14: (-0.632271, -1.42435e-07, 4.80045e-10, -4.47091e-11, 6.57429e-13, -4.36493e-15, 1.40294e-17, -1.77567e-20),
    20: (-1.19401, 2.50312e-06, -6.28166e-09, 2.11966e-10, -3.72303e-12, 2.97405e-14, -1.15161e-16, 1.7407e-19),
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
