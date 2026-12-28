"""US12366729B2/example-7: telephoto lens, 17 elements, 390 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 390 / 2.9
HALF_FIELD = 3.14795

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (439.8093, 8.2, (1.5186, 69.89)),  # 1
    (-1741.2521, 0.1, None),
    (222.5379, 12.0, (1.433852, 95.25)),
    (1393.9654, 97.1809, None),
    (139.4073, 11.0, (1.433852, 95.25)),  # 5
    (-380.4635, 0.105, None),
    (-416.7878, 3.0, (1.68376, 37.64)),
    (192.2903, 59.0562, None),
    (102.4273, 6.6, (1.66382, 27.35)),
    (-401.4769, 0.1362, None),  # 10
    (-360.0793, 1.8, (1.737999, 32.26)),
    (58.7393, 8.8, (1.49782, 82.57)),
    (1167.4655, 16.0689, None),
    (83.8395, 6.2, (1.49782, 82.57)),
    (10090.064, 4.1, None),  # 15
    (690.6259, 1.8, (1.755, 52.33)),
    (60.0805, 14.2286, None),
    (0.0, 7.0861, None),  # 18: stop
    (-246.8276, 1.8, (1.910822, 35.25)),
    (116.7166, 3.8112, None),  # 20
    (-73.3878, 4.1, (1.846663, 23.78)),
    (-39.7299, 1.8, (1.49782, 82.57)),
    (433.0885, 4.6, None),
    (89.2307, 3.8, (1.61266, 44.46)),
    (-1734.6597, 40.2586, None),  # 25
    (55.6338, 5.5, (1.6968, 55.52)),
    (-779.8112, 10.0, None),
    (0.0, 1.5, (1.5168, 63.88)),
    (0.0, 0.1, None),
    (63.5589, 1.5, (1.804, 46.6)),  # 30
    (26.0339, 8.8, (1.61266, 44.46)),
    (-212.3772, 4.7866, None),
    (-69.8293, 1.5, (2.000694, 25.46)),
    (198.2621, 54.0003, None),
]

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
