"""US9939610B2/embodiment-5: wide-angle lens, 5 elements, 1.976 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 1.976 / 2.04
HALF_FIELD = 72.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.6, (1.5336, 56.2)),  # 1
    (3.0558, 0.83, None),
    (3.7993, 0.7, (1.5336, 56.2)),
    (1.3838, 1.3641, None),
    (12.8123, 1.9999, (1.92286, 20.9)),  # 5
    (-6.6751, 0.05, None),
    (0.0, 0.1, None),  # 7: stop
    (3.1977, 0.7, (1.6345, 23.9)),
    (0.8338, 2.4356, (1.5336, 56.2)),
    (-2.5671, 3.1286, None),  # 10
    (0.0, 0.3, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-2.8734, -1.03518e-02, -9.45778e-07, 0.0, 0.0, 0.0),
    4: (-0.619061, -1.62111e-02, -1.68129e-03, 0.0, 0.0, 0.0),
    8: (-4.34843, -3.85851e-03, 9.10721e-03, -6.69302e-03, 1.93123e-03, 0.0),
    9: (-0.790837, -1.01176e-01, -3.87581e-02, 5.24043e-02, -2.98829e-02, 5.75267e-03),
    10: (-4.14903, -1.26985e-02, 2.39974e-03, 5.48453e-04, -3.7794e-05, 0.0),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
