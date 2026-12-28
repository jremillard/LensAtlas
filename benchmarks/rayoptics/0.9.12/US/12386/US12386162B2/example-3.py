"""US12386162B2/example-3: camera lens, 14 elements, 51.6 mm, f/1.86. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 51.6 / 1.86
HALF_FIELD = 23.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-43.62202, 1.8, (1.95375, 32.3)),  # 1
    (62.41759, 5.0, (1.84666, 23.8)),
    (-281.93425, 0.654, None),
    (-167.37782, 5.5, (1.59319, 67.9)),
    (-40.10469, 0.476, None),  # 5
    (0.0, 0.0, None),
    (39.95627, 0.1, (1.56093, 36.6)),
    (41.35117, 6.0, (1.83481, 42.7)),
    (-308.32218, 0.2, None),
    (32.49687, 8.5, (1.49782, 82.6)),  # 10
    (-50.34522, 1.5, (1.58144, 41)),
    (20.84633, 5.4, None),
    (0.0, 11.043, None),  # 13: stop
    (0.0, 3.1, None),
    (-19.87542, 1.1, (1.6727, 32.2)),  # 15
    (-102.49215, 0.2, None),
    (349.06334, 4.8, (1.755, 52.3)),
    (-33.68733, 0.1, (1.56093, 36.6)),
    (-30.204, 1.7, None),
    (-294.17915, 6.9, (1.49782, 82.6)),  # 20
    (-26.73936, 3.0, None),
    (-208.87897, 3.5, (2.00069, 25.5)),
    (-59.64897, 4.172, None),
    (-45.02223, 2.0, (1.62004, 36.4)),
    (-133.33333, 2.419, None),  # 25
    (-45.0, 2.0, (1.62004, 36.4)),
    (224.57692, 11.236, None),
    (0.0, 1.6, (1.5168, 64.1)),
    (0.0, 1.0, None),
]

ASPHERES = {  # surface: K, A4, A6
    7: (0.0, -1.1714e-06, 4.04242e-10),
    19: (0.0, 1.13379e-05, 1.62636e-08),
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
# From surface 27, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[26:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
