"""Miniature camera lens, 6 elements, 4.82 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 3.01604

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    2: (-2.583855, -0.01124263, -0.04236373, 0.07091386, -0.1554732, 0.1793993, -0.1119303, 0.04007139, -0.007846113, 0.0006548249),
    3: (92.0786, -0.05510271, 0.0346166, -0.0859531, 0.1767767, -0.195647, 0.1292403, -0.05086104, 0.01104263, -0.001022863),
    4: (2.976873, -0.0129449, 0.1150628, -0.2432615, 0.4354209, -0.4490906, 0.2654347, -0.08998786, 0.01590791, -0.001083764),
    5: (0.0, -0.116104, 0.350957, -0.6178434, 0.6346235, -0.4605324, 0.2550766, -0.1004878, 0.02358498, -0.002386171),
    6: (0.0, -0.1683836, 0.4967508, -0.7909182, 0.7762338, -0.4862202, 0.1887143, -0.03220088, -0.003918024, 0.001820568),
    7: (1.849826, -0.09878505, 0.2286917, -0.09626816, -0.6986643, 2.139476, -2.999994, 2.32089, -0.9520785, 0.1623987),
    8: (-4.70416, -0.09553706, 0.05288821, -0.1464654, 0.2477821, -0.2386048, 0.1199006, -0.02400013, 0.0, 0.0),
    9: (-0.2166368, -0.07947691, 0.05522778, -0.1778321, 0.2568718, -0.1995825, 0.08056291, -0.01286567, 0.0, 0.0),
    10: (-0.3939838, 0.06140031, -0.0653651, 0.0362162, -0.02004392, 0.00450132, -0.0001665772, 0.0, 0.0, 0.0),
    11: (-4.91367, 0.09095891, -0.1457719, 0.1389026, -0.08415179, 0.02998462, -0.005678888, 0.0004377052, 0.0, 0.0),
    12: (0.0, 0.08305658, -0.1736731, 0.09231189, -0.02489045, 0.002982269, 1.28353e-05, -2.243099e-05, 0.0, 0.0),
    13: (0.0, 0.07012118, -0.1404051, 0.07191806, -0.01814775, 0.002291461, -0.0001174551, 4.863113e-07, 0.0, 0.0),
    14: (4.270619, -0.2554846, 0.1215077, -0.03149555, 0.005015044, -0.0004878929, 2.66377e-05, -6.269945e-07, 0.0, 0.0),
    15: (-8.757146, -0.1369948, 0.0737427, -0.02232579, 0.003898596, -0.0003957048, 2.169251e-05, -4.945457e-07, 0.0, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, -0.1918, None),  # 1
    (2.4, 0.4869, 1.544),
    (248.1196, 0.0783, None),
    (10.0, 0.6306, 1.535),
    (76.4308, 0.03, None),  # 5
    (12.3267, 0.25, 1.671),
    (3.5817, 0.3589, None),
    (4.1212, 0.28, 1.671),
    (5.5557, 0.5192, None),
    (-7.8793, 0.3592, 1.535),  # 10
    (-3.1276, 0.3072, None),
    (0.0, 0.4708, 1.661),
    (0.0, 0.163, None),
    (7.545, 0.4658, 1.535),
    (1.7002, 0.4, None),  # 15
    (0.0, 0.21, 1.517),
    (0.0, 0.4974, None),  # 17
]


def build(table, epd=EPD, angle=0.0, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle or 1.0, flds=[0.0, angle or 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, angle=39.2)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
