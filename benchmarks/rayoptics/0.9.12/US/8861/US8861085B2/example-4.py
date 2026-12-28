"""US8861085B2/example-4: camera lens, 9 elements, 28.59 mm, f/2.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 28.59 / 2.86
HALF_FIELD = 37.12

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (55.759, 3.38, (1.51633, 64.1)),  # 1
    (114.479, 0.2, None),
    (43.822, 1.5, (1.62041, 60.3)),
    (21.579, 4.5, None),
    (63.834, 1.5, (1.48749, 70.2)),  # 5
    (17.764, 14.96, None),
    (26.654, 4.18, (1.834, 37.2)),
    (-36.597, 2.04, (1.6727, 32.1)),
    (46.052, 2.43, None),
    (196.376, 2.15, (1.72916, 54.7)),  # 10
    (-106.712, 1.8, None),
    (0.0, 6.66, None),  # 12: stop
    (-13.039, 1.0, (1.7552, 27.5)),
    (-50.924, 3.24, (1.6516, 58.5)),
    (-15.351, 0.2, None),  # 15
    (-102.727, 3.31, (1.58313, 59.4)),
    (-21.387, 38.58, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0, -2.36497e-05, -9.4995e-09, -9.09637e-11),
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
