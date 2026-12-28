"""US12392998B2/example-9: wide-angle lens, 4 elements, 0.226 mm, f/2.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.226 / 2.94
HALF_FIELD = 59.09

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.1, (1.5168, 64.2)),  # 1
    (0.0, 0.045, (1.52, 47)),
    (-0.9279, 0.098, (1.63, 24)),
    (0.2679, 0.063, None),
    (0.0, 0.1, (1.5168, 64.2)),  # 5
    (0.0, 0.052, (1.52, 47)),  # 6: stop
    (-0.4292, 0.03, None),
    (0.0, 0.1, (1.5168, 64.2)),
    (0.0, 0.137, (1.52, 47)),
    (-0.1556, 0.078, None),  # 10
    (0.0, 0.4, (1.5168, 64.2)),
    (0.0, 0.02, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (8.92526, 3.22132e+02, -2.77789e+04, 2.38806e+06, -1.15657e+08, 2.23681e+09),
    4: (-46.8602, 2.95948e+02, -3.70873e+04, 2.68637e+06, -9.25452e+07, 1.17487e+09),
    7: (16.4987, 9.83713e+00, 2.85516e+04, -1.48153e+07, 3.03313e+09, -2.24996e+11),
    10: (-5.25306, -8.76883e+01, 2.41107e+03, 1.26015e+04, -2.77019e+06, 5.18753e+07),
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
