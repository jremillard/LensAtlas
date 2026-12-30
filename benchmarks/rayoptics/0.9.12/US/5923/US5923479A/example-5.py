"""Wide-angle lens, 11 elements, 20.08897 mm, f/4.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    23: (-1.0, -3.3017e-10, 8.2694e-14, 7.9035e-16, -1.2068e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (99.4872, 3.5215, 1.7859),  # 1
    (8668.3486, 0.4329, None),
    (57.607, 0.9722, 1.48749),
    (17.5453, 6.6586, None),
    (-83.0836, 1.0, 1.717),  # 5
    (29.2751, 9.4332, None),
    (-709.652, 2.9624, 1.717),
    (-40.9467, 26.0911, None),
    (0.0, 2.1833, None),
    (441.2731, 1.1848, 1.72),  # 10
    (23.5649, 2.7936, None),
    (32.4575, 4.7936, 1.72825),
    (219.486, 2.7003, None),
    (-136.4942, 3.0558, 1.51633),
    (-24.8593, 20.4303, None),  # 15
    (132.5575, 9.9762, 1.48749),
    (-22.1073, 1.3989, 1.762),
    (51.8573, 0.4088, None),
    (53.4849, 12.2885, 1.48749),
    (-27.4506, 1.4997, None),  # 20
    (71.3748, 4.688, 1.51823),
    (-140.8943, 1.4915, None),
    (1902000.0, 0.0, 1001.0),
    (0.0, 2.0, 1.694),
    (0.0, 1.5, None),  # 25
    (0.0, 18.5, 1.51633),
    (0.0, 1.0, None),
    (0.0, 50.5, 1.6968),
    (0.0, 1.4998, None),  # 29
]


def build(table, distance=1e10, front=1.0, first=1):
    """first: number of the first row in the lens."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    sm.gaps[0].medium = ConstantIndex(front, "front")
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if first + i - 1 in ASPHERES:
            conic, *terms = ASPHERES[first + i - 1]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the media in front and behind are not air."""
    return 1 / float(opm["analysis_results"]["parax_data"].fod.power)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["bf"] = focus(lens)
out["fg1"] = focal_length(build(ROWS[0:8], first=1))
out["fg2"] = focal_length(build(ROWS[9:29], first=10))
print(json.dumps(out))
