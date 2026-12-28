"""US9201219B2/table-17: camera lens, 11 elements, 89.86 mm, f/2.87. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 89.86 / 2.87
HALF_FIELD = 21.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2254.961, 2.0, (1.6516, 58.4)),  # 1
    (42.516, 15.53, None),
    (52.658, 8.5, (1.72916, 54.7)),
    (-473.334, 2.63, None),
    (106.175, 5.47, (1.497, 81.6)),  # 5
    (-198.05, 8.69, None),
    (-238.065, 1.45, (1.59551, 39.2)),
    (34.324, 4.41, (1.80518, 25.5)),
    (67.445, 6.9, None),
    (0.0, 6.25, None),  # 10: stop
    (-43.265, 1.4, (1.71736, 29.5)),
    (45.438, 8.08, (1.48749, 70.4)),
    (-54.875, 0.25, None),
    (69.236, 6.25, (1.80139, 45.5)),
    (-80.649, 5.68, None),  # 15
    (0.0, 1.5, (1.53172, 48.8)),
    (50.628, 4.96, None),
    (156.419, 4.38, (1.8061, 33.3)),
    (-115.982, 3.0, None),
    (-427.329, 1.45, (1.72342, 38)),  # 20
    (152.155, 74.688874, None),
]

ASPHERES = {  # surface: K, A4
    3: (0.0, -9.26e-08),
    15: (0.0, 1.535e-06),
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
