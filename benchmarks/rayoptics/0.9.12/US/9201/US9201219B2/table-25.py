"""US9201219B2/table-25: camera lens, 10 elements, 89.19 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 89.19 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (461.94, 2.5, (1.72, 50.3)),  # 1
    (41.142, 15.54, None),
    (62.0, 7.49, (1.8061, 33.3)),
    (350.11, 8.0, None),
    (65.687, 7.64, (1.497, 81.6)),  # 5
    (-107.896, 10.82, None),
    (-358.74, 2.0, (1.8042, 46.5)),
    (141.717, 5.31, None),
    (0.0, 8.04, None),  # 9: stop
    (-32.932, 1.4, (1.76182, 26.6)),  # 10
    (0.0, 8.9, (1.497, 81.6)),
    (-33.21, 1.75, None),
    (65.433, 7.0, (1.80139, 45.5)),
    (-144.406, 5.68, None),
    (114.273, 1.5, (1.7552, 27.5)),  # 15
    (47.735, 5.7, None),
    (80.998, 5.75, (1.80518, 25.5)),
    (-92.183, 4.5, None),
    (-72.327, 1.45, (1.72342, 38)),
    (74.154, 66.769575, None),  # 20
]

ASPHERES = {  # surface: K, A4
    14: (0.0, 1.55e-06),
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
