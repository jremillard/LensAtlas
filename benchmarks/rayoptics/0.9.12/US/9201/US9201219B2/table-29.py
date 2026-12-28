"""US9201219B2/table-29: camera lens, 10 elements, 89.97 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 89.97 / 2.88
HALF_FIELD = 21.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1693.954, 2.5, (1.65844, 50.8)),  # 1
    (41.055, 13.16, None),
    (56.198, 7.49, (1.8061, 33.3)),
    (341.413, 7.0, None),
    (68.292, 7.64, (1.497, 81.6)),  # 5
    (-117.375, 9.23, None),
    (-333.385, 2.0, (1.7725, 49.6)),
    (135.704, 5.32, None),
    (0.0, 7.35, None),  # 9: stop
    (-35.492, 1.4, (1.74077, 27.8)),  # 10
    (168.532, 8.9, (1.497, 81.6)),
    (-34.595, 3.34, None),
    (58.068, 6.0, (1.80139, 45.5)),
    (-199.754, 5.68, None),
    (113.267, 1.5, (1.7552, 27.5)),  # 15
    (45.735, 5.96, None),
    (104.425, 5.27, (1.80518, 25.5)),
    (-105.748, 4.31, None),
    (-86.718, 1.45, (1.54814, 45.8)),
    (67.844, 66.7564, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.564e-06),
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
