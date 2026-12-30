# Camera lens, 4 elements, 6.1 mm, f/2.79

- lens: US6043941A/table-6
- source: US6043941A
- example: Embodiment 6 (Table 6) in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.1
- f_number: 2.79
- half_field_deg: 29.3
- wavelength_um: 0.5461
- reading: AI

## Description

A camera lens by Fuji Photo Optical Co., Ltd. from the patent "Image-forming lens having four lens
elements". It has 4 elements with spherical surfaces only. The focal length is 6.1 mm at f/2.79,
with a half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.033 | 2.1 | 1.84224 / 41.8 | element 1 |
| 2 | 3.548 | 1.2 | air |  |
| 3 | -987.27 | 1.5 | 1.85504 / 23.6 | element 2 |
| 4 | -26.373 | 3.4 | air |  |
| 5 | infinity | 2.2 | air | stop |
| 6 | 25.892 | 2 | 1.80831 / 46.3 | element 3 |
| 7 | -4.003 | 0.2 | air |  |
| 8 | -3.495 | 0.6 | 1.85504 / 23.6 | element 4 |
| 9 | -5.249 | 0 | air |  |
| 10 | infinity | 4.2 | 1.51825 / 63.8 | cover glass or filter |
| 11 | infinity | 6.110866 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.1 | mm | 0.095 | printed | Embodiment 6 (Table 6) in text.md |
| bf_lens | paraxial focus from surface 9, plate counted as thickness / index |  | 9 | mm | 0.15 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints thicknesses with one decimal only. That is why the focal length and the back
  focal length follow within about 1 % and not better.
- The printed back focal length of 9 mm counts from the last lens surface (9), with the plane plate
  as thickness divided by index.
- Check with real rays: at the printed F-number all light from the middle of the picture meets
  within 0.014 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
