"""US12386162B2/example-28: camera lens, 11 elements, 85 mm, f/1.83. RayOptics 0.9.12.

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
EPD = 85 / 1.83
HALF_FIELD = 14.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-72.98373, 2.5, (1.6727, 32.2)),  # 1
    (-170.26652, 0.3, None),
    (117.64422, 4.5, (1.94595, 18)),
    (186.71439, 0.436, None),
    (189.1382, 6.0, (1.72916, 54.6)),  # 5
    (-151.29429, 0.1, None),
    (50.47764, 7.0, (1.72916, 54.6)),
    (72.74698, 0.2, None),
    (40.25986, 11.919, (1.59282, 68.7)),
    (-195.06452, 2.5, (1.6727, 32.2)),  # 10
    (26.55143, 6.702, None),
    (0.0, 18.306, None),  # 12: stop
    (-29.45199, 1.5, (1.64769, 33.7)),
    (-432.91007, 1.5, None),
    (95.51607, 5.0, (1.77377, 47.2)),  # 15
    (-57.35798, 1.5, None),
    (-90.11025, 4.5, (1.497, 81.6)),
    (-33.31937, 8.127, None),
    (17922.258, 4.0, (1.94595, 18)),
    (-128.51263, 6.878, None),  # 20
    (-63.86657, 2.0, (1.64769, 33.7)),
    (153.63984, 16.721, None),
    (0.0, 2.0, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    16: (0.0, 4.53083e-06, 3.16311e-09, -8.83761e-12, 1.81194e-14),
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
# From surface 22, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[21:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
