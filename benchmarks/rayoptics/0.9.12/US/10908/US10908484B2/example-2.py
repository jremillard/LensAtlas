"""Projection lens with an image inside, 32 elements, 7.64 mm, f/3.016. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 54
EPD = 0.38  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (2.6571, 2.9115e-06, -8.7189e-10, 3.9271e-13, 2.2225e-17, 0.0),
    36: (0.0, 1.0424e-05, -8.5574e-09, 5.6578e-12, 4.2587e-16, -6.1509e-18),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (126.773, 8.6, 1.70154),  # 1
    (80.436, 9.772, None),
    (87.744, 6.667, 1.834),
    (56.231, 18.003, None),
    (91.681, 5.712, 1.91082),  # 5
    (50.966, 14.753, None),
    (137.901, 9.007, 1.8061),
    (40.972, 16.323, None),
    (16368.255, 3.386, 1.90366),
    (51.089, 21.67, None),  # 10
    (-34.46, 3.302, 1.84666),
    (-256.185, 8.607, None),
    (-83.789, 9.702, 1.91082),
    (-54.085, 0.395, None),
    (-403.573, 16.981, 1.69895),  # 15
    (-63.337, 0.3, None),
    (184.553, 8.122, 1.91082),
    (-975.628, 88.599, None),
    (72.852, 2.307, 1.834),
    (38.568, 5.588, None),  # 20
    (63.386, 9.977, 1.437),
    (-95.768, 0.823, None),
    (64.763, 9.366, 1.437),
    (-145.831, 0.441, None),
    (103.908, 2.488, 1.8061),  # 25
    (43.974, 3.77, None),
    (55.102, 15.995, 1.437),
    (-41.157, 0.319, None),
    (-66.0, 3.5, 1.90366),
    (-217.687, 0.573, None),  # 30
    (39.624, 11.772, 1.437),
    (-128.343, 0.89, None),
    (-535.421, 3.278, 1.90366),
    (29.443, 14.604, None),
    (-239.851, 7.091, 1.8086),  # 35
    (-45.855, 12.638, None),
    (249.623, 7.213, 1.80809),
    (-136.009, 0.3, None),
    (50.847, 8.046, 1.59282),
    (127.865, 8.0, None),  # 40
    (0.0, 30.048, None),
    (-47.686, 5.931, 1.5927),
    (-36.057, 0.481, None),
    (-42.381, 3.999, 1.70154),
    (90.657, 12.716, None),  # 45
    (-72.485, 10.457, 1.91082),
    (-39.244, 37.864, None),
    (-183.256, 9.97, 1.48749),
    (-51.461, 58.594, None),
    (-31.476, 2.188, 1.80518),  # 50
    (-43.961, 0.497, None),
    (-155.226, 5.272, 1.53775),
    (-38.438, 9.438, None),
    (0.0, 26.24, None),
    (-30.565, 2.285, 1.6727),  # 55
    (288.795, 0.35, None),
    (62.902, 9.779, 1.437),
    (-47.195, 0.724, None),
    (113.167, 8.323, 1.59522),
    (-57.715, 5.329, None),  # 60
    (-40.187, 3.4, 1.7859),
    (95.416, 5.957, None),
    (-1140.356, 9.434, 1.53775),
    (-50.897, 1.643, None),
    (252.051, 9.639, 1.80518),  # 65
    (-82.63, 17.047, None),
    (0.0, 85.0, 1.5168),
    (0.0, 4.0, None),
    (0.0, 3.0, 1.48749),
    (0.0, 1.5, None),  # 70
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
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
print(json.dumps(out))
