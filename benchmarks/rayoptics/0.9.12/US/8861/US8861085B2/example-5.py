"""US8861085B2/example-5: camera lens, 9 elements, 28.12 mm, f/2.87. RayOptics 0.9.12.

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
EPD = 28.12 / 2.87
HALF_FIELD = 37.58

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (123.571, 2.61, (1.48749, 70.2)),  # 1
    (328.993, 0.2, None),
    (41.247, 1.5, (1.62041, 60.3)),
    (21.552, 12.06, None),
    (128.134, 1.5, (1.51633, 64.1)),  # 5
    (17.488, 8.48, None),
    (24.155, 4.37, (1.834, 37.2)),
    (-29.326, 1.6, (1.72825, 28.5)),
    (219.691, 2.11, None),
    (4173.16, 1.8, (1.72916, 54.7)),  # 10
    (-135.601, 2.0, None),
    (0.0, 6.0, None),  # 12: stop
    (-15.119, 1.78, (1.7552, 27.5)),
    (-204.534, 3.76, (1.6516, 58.5)),
    (-17.65, 0.2, None),  # 15
    (-120.626, 3.0, (1.58313, 59.4)),
    (-23.486, 37.9, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, -2.57033e-05, -2.05401e-09, -5.98214e-10, 2.17418e-12),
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
