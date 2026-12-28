"""US9201219B2/table-64: camera lens, 10 elements, 89.77 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 89.77 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (305.177, 2.5, (1.72916, 54.7)),  # 1
    (41.868, 14.23, None),
    (58.765, 7.2, (1.7495, 35.3)),
    (0.0, 3.02, None),
    (63.462, 10.89, (1.497, 81.6)),  # 5
    (-119.178, 8.58, None),
    (-117.585, 1.8, (1.64769, 33.8)),
    (101.926, 4.35, None),
    (0.0, 6.72, None),  # 9: stop
    (-34.067, 2.0, (1.72825, 28.3)),  # 10
    (449.442, 8.64, (1.497, 81.6)),
    (-33.304, 0.25, None),
    (88.965, 4.96, (1.8061, 40.7)),
    (-109.811, 5.5, None),
    (594.325, 1.65, (1.72825, 28.3)),  # 15
    (66.581, 5.54, None),
    (120.345, 5.3, (1.80518, 25.5)),
    (-77.738, 6.24, None),
    (-60.917, 1.65, (1.64769, 33.8)),
    (185.828, 67.369818, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.192e-06, 1.752e-10),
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
