"""Projection television lens with field lens, 13.5 mm F/2.4, embodiment 5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 0.68  # no value depends on it
DISTANCE = 1118.0  # of the object

ASPHERES = {  # surface: K, A4, A6, A8, A10
    24: (-0.5549417, 3.9028401e-07, 1.3076755e-09, 1.3015012e-12, -6.1728323e-15),
    25: (-1.063093, 1.123214e-07, 1.6989857e-08, -1.2407091e-10, 3.4614369e-13),
    26: (-0.5344878, -3.6269359e-06, -5.1342527e-08, -3.7697598e-11, 3.3861608e-13),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (77.19863, 1.433856, 1.64769),  # 1
    (53.22559, 6.324664, None),
    (66.76286, 1.19975, 1.84666),
    (44.45651, 12.3501, None),
    (85.71198, 13.34482, 1.78472),  # 5
    (-363.9079, 2.644542, None),
    (80.51025, 6.448506, 1.62041),
    (25.18035, 14.63462, None),
    (-78.02526, 1.211743, 1.583126),
    (41.85947, 16.74787, None),  # 10
    (149.0492, 13.83491, 1.5938),
    (-38.3382, 0.1999994, None),
    (-434.1413, 1.2, 1.603001),
    (29.54462, 20.97943, None),
    (52.26723, 13.60528, 1.74077),  # 15
    (-478.2729, 3.747369, None),
    (-50.55113, 25.0, 1.51742),
    (-47.19442, 14.25737, None),
    (-66.49834, 9.010666, 1.755199),
    (32.84297, 5.629245, 1.62),  # 20
    (-60.52164, 4.22716, None),
    (-678.0777, 2.0, 1.567322),
    (-1597.84, 4.279728, None),
    (54.44041, 17.30742, 1.670029),
    (-125.039, 48.33528, None),  # 25
    (30.0, 6.0, 1.5168),
    (0.0, 1.1, None),
    (0.0, 2.74, 1.471693),
    (0.0, 1.640302, None),  # 29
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
out["f_front"] = focal_length(build(ROWS[0:25], first=1))
print(json.dumps(out))
