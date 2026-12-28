"""US12386162B2/example-31: camera lens, 12 elements, 85 mm, f/1.42. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 85 / 1.42
HALF_FIELD = 14.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-79.06766, 3.0, (1.6727, 32.2)),  # 1
    (104.61579, 5.11, None),
    (243.58488, 6.5, (1.94595, 18)),
    (-628.66078, 0.3, None),
    (109.12437, 16.5, (1.59282, 68.6)),  # 5
    (-110.85187, 0.1, None),
    (63.25612, 11.5, (1.7725, 49.6)),
    (360.60495, 0.2, None),
    (52.11101, 8.5, (1.59282, 68.7)),
    (88.79834, 0.2, None),  # 10
    (71.03249, 8.5, (1.59282, 68.6)),
    (-790.772, 2.5, (1.85025, 30)),
    (30.29304, 9.299, None),
    (0.0, 23.433, None),  # 14: stop
    (-35.50553, 1.5, (1.6727, 32.2)),  # 15
    (-19114.075, 1.5, None),
    (96.59624, 6.0, (1.77377, 47.2)),
    (-65.15132, 1.5, None),
    (-154.43166, 6.0, (1.497, 81.6)),
    (-40.92465, 3.5, None),  # 20
    (-793.0936, 4.0, (1.94595, 18)),
    (-123.62638, 9.551, None),
    (-59.68219, 2.0, (1.64769, 33.7)),
    (388.46258, 11.071, None),
    (0.0, 2.0, (1.5168, 63.9)),  # 25
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.31502e-07, -4.6901e-11, 1.13722e-14, -8.3454e-18),
    18: (0.0, 2.9656e-06, 2.23513e-09, -5.41262e-12, 7.26232e-15),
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
# From surface 24, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[23:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
