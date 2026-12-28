"""US9201219B2/table-61: camera lens, 10 elements, 89.99 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 89.99 / 2.88
HALF_FIELD = 21.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (350.638, 2.5, (1.713, 53.9)),  # 1
    (41.817, 13.01, None),
    (58.203, 7.06, (1.834, 37.3)),
    (782.988, 4.08, None),
    (64.861, 11.0, (1.497, 81.6)),  # 5
    (-121.379, 7.52, None),
    (-139.008, 1.8, (1.69895, 30)),
    (113.364, 5.49, None),
    (0.0, 6.26, None),  # 9: stop
    (-36.57, 2.0, (1.8061, 33.3)),  # 10
    (269.178, 8.64, (1.497, 81.6)),
    (-33.267, 0.25, None),
    (99.829, 4.96, (1.80101, 40.9)),
    (-110.071, 8.1, None),
    (-1728.669, 1.65, (1.54814, 45.8)),  # 15
    (70.447, 3.34, None),
    (118.91, 5.3, (1.834, 37.3)),
    (-78.477, 5.09, None),
    (-60.343, 1.65, (1.59551, 39.2)),
    (138.948, 67.783045, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6
    14: (0.0, 9.125e-07, 2.098e-10),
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
