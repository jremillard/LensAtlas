"""US7432974B2/table-1: camera lens, 5 elements, 5.55 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 5.55 / 2.88
HALF_FIELD = 32.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number) or index
    (13.9598, 2.42, (1.84666, 23.78)),  # 1
    (56.3701, 0.27, None),
    (7.6185, 0.87, (1.48749, 70.21)),
    (2.4917, 3.3154, None),
    (0.0, 1.0735, None),  # 5: stop
    (-8.2879, 0.8, (1.84666, 23.78)),
    (10.5, 3.79, (1.72916, 54.68)),
    (-5.2842, 0.15, None),
    (9.8776, 3.37, (1.56384, 60.67)),
    (-13.3796, 2.71, None),  # 10
    (0.0, 2.32, (1.51633, 64.14)),
    (0.0, 1.6, None),
    (0.0, 0.8, (1.51633, 64.14)),
    (0.0, 1.0048, None),
    (0.0, 0.000238, 1.89419),  # 15
]

ASPHERES = {  # surface: K, A4, A6
    9: (0.0, -3.693e-04, 7.0898e-07),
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
    sm.add_surface(
        [radius, thickness, *(glass if isinstance(glass, tuple) else [glass] if glass else [])]
    )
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


# RayOptics gives the rear focal length. The image is in glass: divide by its index to get 1 / power.
lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl / 1.89419}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
