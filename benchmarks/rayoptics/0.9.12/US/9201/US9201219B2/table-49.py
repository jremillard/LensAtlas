"""US9201219B2/table-49: camera lens, 10 elements, 90.04 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 90.04 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1977.748, 2.5, (1.8061, 40.7)),  # 1
    (47.374, 11.87, None),
    (64.269, 7.09, (1.8061, 33.3)),
    (-893.056, 3.58, None),
    (66.415, 10.0, (1.497, 81.6)),  # 5
    (-121.009, 10.33, None),
    (-101.977, 1.8, (1.62004, 36.3)),
    (206.839, 3.67, None),
    (0.0, 6.87, None),  # 9: stop
    (-32.907, 2.0, (1.6727, 32.2)),  # 10
    (716.307, 7.88, (1.497, 81.6)),
    (-33.126, 1.84, None),
    (176.357, 5.65, (1.80139, 45.5)),
    (-98.056, 5.5, None),
    (-602.49, 1.65, (1.51742, 52.2)),  # 15
    (78.473, 3.12, None),
    (119.015, 5.32, (1.8045, 39.6)),
    (-78.728, 5.05, None),
    (-61.01, 1.65, (1.59551, 39.2)),
    (149.789, 69.852993, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.099e-07, 2.694e-10),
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
