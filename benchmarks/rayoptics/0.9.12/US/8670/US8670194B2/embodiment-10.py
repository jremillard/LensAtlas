"""US8670194B2/embodiment-10: camera lens, 8 elements, 14.49 mm, f/2.58. RayOptics 0.9.12.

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
EPD = 14.49 / 2.58
HALF_FIELD = 37.1889

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.0531, 0.5, (1.65308, 58.3)),  # 1
    (7.2806, 2.18, None),
    (55.6514, 0.5, (1.59789, 61.6)),
    (13.1823, 0.2, None),
    (8.7213, 2.7556, (1.80422, 46.5)),  # 5
    (-95.3257, 1.1055, None),
    (0.0, 4.7414, None),  # 7: stop
    (-5.2693, 0.5, (1.72218, 28.1)),
    (-43.909, 0.01, (1.56732, 42.8)),
    (-43.909, 2.3931, (1.772, 50)),  # 10
    (-6.5063, 2.034, None),
    (30.561, 3.6102, (1.59, 59)),
    (-13.8265, 1.2, None),
    (-29.799, 0.7, (1.689, 31)),
    (0.0, 14.469619, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.44e-04, -9.62e-07, 1.11e-07, 3.72e-09),
    12: (0.0, 1.25e-04, -6.25e-06, 8.97e-08, -4.04e-10),
    13: (0.0, 2.18e-04, -7.76e-06, 9.95e-08, -3.61e-10),
    14: (0.0, 1.6e-04, -6.6e-06, 1.07e-07, -6.59e-10),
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
