"""US8896941B2/table-2: camera lens, 7 elements, 36 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 36 / 1.85
HALF_FIELD = 22.79

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (424.2496, 1.4, (1.51633, 64.15)),  # 1
    (23.2189, 5.29, None),
    (26.1583, 5.92, (1.72916, 54.68)),
    (-273.1932, 0.1, None),
    (14.9149, 2.48, (1.7725, 49.6)),  # 5
    (12.3301, 7.58, None),
    (0.0, 10.4271, None),  # 7: stop
    (-15.0479, 3.0, (1.84666, 23.78)),
    (-274.2622, 0.24, None),
    (-155.0749, 6.0, (1.7725, 49.6)),  # 10
    (-22.0079, 0.1, None),
    (164.5291, 0.1, (1.55389, 38.09)),
    (164.5291, 4.87, (1.804, 46.58)),
    (-31.2668, 37.0, None),
    (0.0, 1.5, (1.51633, 64.15)),  # 15
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8
    12: (1.0, -7.087e-06, 8.6197e-10, 1.4544e-11),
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
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
