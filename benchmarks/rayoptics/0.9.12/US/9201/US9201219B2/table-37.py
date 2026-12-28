"""US9201219B2/table-37: camera lens, 10 elements, 89.78 mm, f/2.87. RayOptics 0.9.12.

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
EPD = 89.78 / 2.87
HALF_FIELD = 21.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (801.15, 2.5, (1.66755, 41.9)),  # 1
    (43.839, 17.638, None),
    (57.889, 7.49, (1.8061, 33.3)),
    (1118.478, 3.944, None),
    (82.838, 7.64, (1.497, 81.6)),  # 5
    (-171.499, 10.144, None),
    (-197.079, 2.0, (1.56883, 56)),
    (110.909, 5.56, None),
    (0.0, 7.484, None),  # 9: stop
    (-33.934, 1.4, (1.80518, 25.5)),  # 10
    (447.167, 8.5, (1.497, 81.6)),
    (-32.827, 0.25, None),
    (74.739, 5.572, (1.80101, 40.9)),
    (-133.789, 5.68, None),
    (210.515, 1.5, (1.76182, 26.6)),  # 15
    (61.029, 4.786, None),
    (210.371, 4.99, (1.80518, 25.5)),
    (-71.924, 4.434, None),
    (-59.278, 1.45, (1.56732, 42.8)),
    (235.864, 71.810484, None),  # 20
]

ASPHERES = {  # surface: K, A4
    7: (0.0, 2.067e-07),
    14: (0.0, 1.399e-06),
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
