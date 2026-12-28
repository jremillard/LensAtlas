"""US9201219B2/table-52: camera lens, 10 elements, 90.52 mm, f/2.88. RayOptics 0.9.12.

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
EPD = 90.52 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1977.151, 2.5, (1.744, 44.9)),  # 1
    (49.169, 13.03, None),
    (60.871, 7.12, (1.8045, 39.6)),
    (1681.316, 4.89, None),
    (66.12, 10.98, (1.48749, 70.4)),  # 5
    (-118.685, 8.95, None),
    (-67.315, 1.8, (1.56732, 42.8)),
    (197.923, 3.79, None),
    (0.0, 6.54, None),  # 9: stop
    (-35.792, 2.0, (1.64769, 33.8)),  # 10
    (1710.229, 7.52, (1.497, 81.6)),
    (-34.24, 2.05, None),
    (126.928, 6.0, (1.6935, 53.2)),
    (-112.336, 5.5, None),
    (4344.585, 1.65, (1.54814, 45.8)),  # 15
    (85.211, 2.94, None),
    (116.847, 3.62, (1.834, 37.3)),
    (-103.779, 7.17, None),
    (-73.685, 1.65, (1.62004, 36.3)),
    (153.595, 67.394384, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 1.091e-06, 3.256e-10),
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
