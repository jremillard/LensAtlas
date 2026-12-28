"""US9001440B2/table-17: camera lens, 10 elements, 36.12 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 36.12 / 2.9
HALF_FIELD = 22.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (258.572, 1.5, (1.76932, 48.7)),  # 1
    (20.334, 16.806, None),
    (32.19, 5.67, (1.835, 37.3)),
    (-72.697, 1.162, None),
    (267.166, 6.741, (1.58031, 54.8)),  # 5
    (-16.057, 1.2, (1.58144, 40.9)),
    (126.981, 7.0, None),
    (0.0, 2.636, None),  # 8: stop
    (-18.604, 1.2, (1.68893, 31.2)),
    (33.506, 4.471, (1.497, 81.6)),  # 10
    (-27.091, 0.2, None),
    (100.342, 3.329, (1.7, 56.5)),
    (-34.961, 3.0, None),
    (119.502, 1.2, (1.49745, 69.1)),
    (42.359, 6.393, None),  # 15
    (-224.093, 2.787, (1.834, 37.3)),
    (-47.744, 0.759, None),
    (-33.324, 1.2, (1.7725, 49.6)),
    (-45.404, 36.000879, None),
]

ASPHERES = {  # surface: K, A4, A6
    13: (0.0, 6.927e-06, 5.551e-09),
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
