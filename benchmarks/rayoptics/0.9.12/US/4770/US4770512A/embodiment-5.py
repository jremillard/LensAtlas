"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from opticalglass.opticalmedium import ConstantIndex
from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (0.0, 9.6182e-07, 1.5558e-10, 9.1534e-15, 5.7286e-19),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (242.7225, 10.709, 1.6228),  # 1
    (95.0823, 44.6429, None),
    (1269.4171, 25.0188, 1.6223),
    (-272.5227, 9.2857, None),
    (344.7205, 13.5714, 1.80518),  # 5
    (-1839.869, 3.5714, None),
    (-466.1647, 5.8929, 1.66998),
    (103.5518, 27.5433, None),
    (92.8098, 26.25, 1.816),
    (-241.6409, 0.5532, None),  # 10
    (-735.4914, 5.4714, 1.58904),
    (129.798, 14.0029, None),
    (0.0, 18.8214, None),
    (-76.2543, 8.2004, 1.504),
    (-97.1871, 8.9286, None),  # 15
    (-80.7619, 5.6336, 1.84666),
    (268.1878, 26.1268, 1.7725),
    (-90.0288, 0.3571, None),
    (-15386.1909, 18.6429, 1.816),
    (-116.8505, 134.285831, None),  # 20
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


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
out["f_I"] = focal_length(build(ROWS[0:4], first=1))
out["f_In"] = focal_length(build(ROWS[0:2], first=1))
print(json.dumps(out))
