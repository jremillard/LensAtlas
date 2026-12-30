"""Lens of a camera for three colors with prism, 8 elements, 7.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 0.36  # no value depends on it

POSITIONS = {  # d15, d18
    1: (0.7904, 0.0045),
    2: (0.5983, 0.1918),
    3: (0.0, 0.796),
}

ASPHERES = {  # surface: K, A2, A4, A6
    3: (154.566, 0.0081, 3.0566e-05, -2.2647e-08),
    13: (-0.8011, 0.0005, 1.4155e-05, -1.0778e-08),
}  # fmt: skip


def rows(d15, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (72.89114, 3.0, 1.5725),  # 1
        (19.09028, 5.019351, None),
        (170.0669, 1.99998, 1.6229),
        (16.06152, 27.8568, None),
        (-60.58913, 2.4, 1.6516),  # 5
        (20.62192, 5.8, 1.7552),
        (-55.68347, 25.75514, None),
        (0.0, 2.736807, None),
        (187.0437, 5.2, 1.523),
        (-10.67661, 2.2, 1.805),  # 10
        (-38.63693, 7.863017, None),
        (139.4467, 7.805505, 1.6229),
        (-16.9678, 1.5, None),
        (0.0, 35.335, 1.6034),
        (0.0, d15, None),  # 15
        (0.0, 1.5, 1.7847),
        (-78.69214, 5.235, None),
        (0.0, d18, None),  # 18
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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
                coefs=[*terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["bf_3"] = focus(lens)
print(json.dumps(out))
