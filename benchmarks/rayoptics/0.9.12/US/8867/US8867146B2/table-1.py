"""US8867146B2/table-1: camera lens, 5 elements, 36.2 mm, f/2.95. RayOptics 0.9.12.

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
EPD = 36.2 / 2.95
HALF_FIELD = 31.335

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (24.2544, 2.2, (1.6779, 54.89)),  # 1
    (11.6621, 1.35, None),
    (16.4363, 2.45, (1.883, 40.76)),
    (46.2388, 0.6, None),
    (0.0, 2.6, None),  # 5
    (0.0, 4.0423, None),  # 6: stop
    (0.0, 3.1, None),
    (-10.8832, 1.8, (1.8081, 22.76)),
    (-24.2875, 5.0, (1.755, 52.32)),
    (-13.2442, 0.2, None),  # 10
    (87.6191, 4.55, (1.59319, 67.87)),
    (-46.9312, 36.4934, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.6856, 0.0, 0.0, 0.0, 0.0),
    2: (0.6736, -6.8586e-05, -9.4226e-07, 7.6823e-09, -2.6651e-10),
    12: (6.9227, 2.0738e-05, 1.914e-09, 2.2006e-10, -2.5793e-13),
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
# From surface 12, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
